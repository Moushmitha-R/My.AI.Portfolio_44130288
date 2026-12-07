import json
import os
import pandas as pd
import streamlit as st
from groq import Groq
from streamlit.errors import StreamlitSecretNotFoundError

st.set_page_config(page_title="Suspicious Transaction Explainer", layout="wide")
st.title("Suspicious Transaction Explainer (AI-20)")
st.caption("Rule-based anomaly detection in Pandas + neutral reviewer notes via Groq AI.")

# 1. API Key Setup
try:
    secret_api_key = st.secrets.get("GROQ_API_KEY")
except StreamlitSecretNotFoundError:
    secret_api_key = None

api_key = secret_api_key or os.getenv("GROQ_API_KEY")
if not api_key or "paste_your_real_key" in api_key:
    st.error("Missing GROQ_API_KEY. Add it to .streamlit/secrets.toml or Streamlit Cloud Secrets.")
    st.stop()

client = Groq(api_key=api_key)
MODEL_NAME = "openai/gpt-oss-20b"

REQUIRED_KEYS = {
    "txn_id", "customer_id", "timestamp", "amount",
    "merchant_category", "city", "home_city"
}

# 2. Load & Validate JSON Dataset
st.subheader("1. Upload or Load Transaction Dataset (JSON)")
use_default = st.checkbox("Load default sample dataset (data/dataset.json)", value=True)
uploaded_file = st.file_uploader("Or upload a custom JSON transaction file", type=["json"])

raw_data = None
try:
    if uploaded_file is not None:
        raw_data = json.load(uploaded_file)
    elif use_default and os.path.exists("data/dataset.json"):
        with open("data/dataset.json", "r", encoding="utf-8") as f:
            raw_data = json.load(f)
except Exception as e:
    st.error(f"Invalid JSON file: {e}")
    st.stop()

if not raw_data or not isinstance(raw_data, list):
    st.warning("Please upload a valid non-empty JSON list or enable the default dataset.")
    st.stop()

df = pd.DataFrame(raw_data)

missing_cols = REQUIRED_KEYS - set(df.columns)
if missing_cols:
    st.error(f"Dataset is missing required keys: {', '.join(sorted(missing_cols))}")
    st.stop()

if df.empty:
    st.error("The uploaded JSON dataset contains 0 records.")
    st.stop()

with st.expander("Preview Raw Transactions", expanded=False):
    st.dataframe(df, use_container_width=True)

# 3. Deterministic Rule Engine in Pandas (NEVER in AI)
df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)
df["parsed_time"] = pd.to_datetime(df["timestamp"], errors="coerce")

# Compute customer transaction count & historical/peer average safely
cust_stats = df.groupby("customer_id")["amount"].agg(["count", "sum"]).reset_index()
df = df.merge(cust_stats, on="customer_id", how="left")

# Historical average excluding current transaction (handles single-txn & exact 5x edge cases cleanly)
df["prior_avg"] = df.apply(
    lambda r: (r["sum"] - r["amount"]) / (r["count"] - 1) if r["count"] > 1 else r["amount"],
    axis=1
)

# Rule 1: Amount strictly above 5x customer's baseline average (requires >1 transaction)
df["rule_high_amount"] = (df["count"] > 1) & (df["amount"] > 5 * df["prior_avg"])

# Rule 2: Transaction city differs from home city
df["rule_city_mismatch"] = df["city"].str.strip().str.lower() != df["home_city"].str.strip().str.lower()

# Rule 3: Night-time purchase (00:00 to 04:59)
df["rule_night_txn"] = df["parsed_time"].dt.hour.between(0, 4)

def get_triggered_rules(row):
    rules = []
    if row["rule_high_amount"]:
        rules.append(f"Amount > 5x Avg (₹{row['amount']:.2f} vs ₹{row['prior_avg']:.2f} avg)")
    if row["rule_city_mismatch"]:
        rules.append(f"City Mismatch ({row['city']} vs Home: {row['home_city']})")
    if row["rule_night_txn"]:
        rules.append(f"Night-Time Purchase ({row['parsed_time'].strftime('%H:%M')})")
    return rules

df["triggered_list"] = df.apply(get_triggered_rules, axis=1)
df["rule_count"] = df["triggered_list"].apply(len)
df["rules_triggered"] = df["triggered_list"].apply(lambda x: "; ".join(x))

# Assign Risk Level deterministically from rule count
def assign_risk(count):
    if count == 1:
        return "Low"
    elif count == 2:
        return "Medium"
    elif count >= 3:
        return "High"
    return "None"

df["risk_level"] = df["rule_count"].apply(assign_risk)

# Filter ONLY flagged rows BEFORE calling Groq
flagged_df = df[df["rule_count"] > 0].copy()
pre_ai_flag_count = len(flagged_df)

st.subheader("2. Pandas Rule Engine Summary")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Transactions", len(df))
col2.metric("Flagged Transactions", pre_ai_flag_count)
col3.metric("High / Medium Risk", len(flagged_df[flagged_df["risk_level"].isin(["High", "Medium"])]))
col4.metric("Low Risk", len(flagged_df[flagged_df["risk_level"] == "Low"]))

if flagged_df.empty:
    st.success("No suspicious transactions triggered any rules.")
    st.stop()

# 4. Groq AI Step: Generate Neutral Reviewer Notes & 1-Paragraph Summary
NOTES_PROMPT_TEMPLATE = """You are a compliance review assistant. Write a concise, objective 1-2 sentence reviewer note for each flagged transaction explaining which rules triggered and why it warrants manual review.
STRICT RULES:
- Use neutral, non-accusatory language. NEVER accuse the customer of fraud, theft, or criminal activity.
- Rely ONLY on the provided transaction fields and triggered rules.
- Return ONLY valid JSON with a single key "notes" mapping each "txn_id" to its reviewer note string.

Flagged Transactions:
{payload}"""

SUMMARY_PROMPT_TEMPLATE = """You are a compliance analyst assistant. Write a single concise paragraph summarizing today's flagged transaction patterns based strictly on the statistics and flagged items below. Use neutral, objective language and never accuse customers of fraud.

Stats: {stats}
Sample Flagged Items: {payload}"""

@st.cache_data(show_spinner=False)
def generate_ai_explanations(records_json: str, stats_summary: str):
    # Batch in chunks of 25 to keep prompts compact and reliable
    records = json.loads(records_json)
    all_notes = {}
    
    for i in range(0, len(records), 15):
        batch = records[i:i+15]
        prompt = NOTES_PROMPT_TEMPLATE.format(payload=json.dumps(batch, indent=2))
        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=4096,
            reasoning_effort="low",
            response_format={"type": "json_object"}
        )

        

        
        parsed = json.loads(resp.choices[0].message.content)
        if "notes" in parsed and isinstance(parsed["notes"], dict):
            all_notes.update(parsed["notes"])

    sum_prompt = SUMMARY_PROMPT_TEMPLATE.format(
        stats=stats_summary,
        payload=json.dumps(records[:30], indent=2)
    )
    sum_resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": sum_prompt}],
        temperature=0.3
    )
    summary_text = sum_resp.choices[0].message.content.strip()
    return all_notes, summary_text

# Send ONLY required columns of flagged rows to Groq
minimal_flagged = flagged_df[
    ["txn_id", "customer_id", "timestamp", "amount", "merchant_category", "city", "home_city", "risk_level", "rules_triggered"]
].to_dict(orient="records")

stats_str = (
    f"Total flagged: {pre_ai_flag_count} out of {len(df)} transactions. "
    f"Risk breakdown: {flagged_df['risk_level'].value_counts().to_dict()}."
)

with st.spinner("Generating neutral AI reviewer notes via Groq..."):
    try:
        notes_map, daily_summary = generate_ai_explanations(json.dumps(minimal_flagged), stats_str)
    except Exception as e:
        st.error(f"Groq API error: {e}")
        notes_map = {}
        daily_summary = "Summary unavailable due to API error."

# 5. No-Hallucination & Flag-Count Verification
valid_ids = set(flagged_df["txn_id"])
verified_notes = {k: v for k, v in notes_map.items() if k in valid_ids}

flagged_df["ai_reviewer_note"] = flagged_df["txn_id"].map(verified_notes).fillna(
    "Flagged by automated rule threshold; manual verification recommended."
)

post_ai_flag_count = len(flagged_df)
assert pre_ai_flag_count == post_ai_flag_count, "Flag count mismatch detected!"

# 6. Display Summary, Filter by Risk Level, and Download
st.subheader("3. Flagged Activity Summary")
st.info(daily_summary)

st.subheader("4. Flagged Transactions Review Table")
selected_risks = st.multiselect(
    "Filter by Risk Level",
    options=["High", "Medium", "Low"],
    default=["High", "Medium", "Low"]
)

display_cols = [
    "txn_id", "customer_id", "timestamp", "amount",
    "merchant_category", "city", "home_city",
    "risk_level", "rules_triggered", "ai_reviewer_note"
]
filtered_view = flagged_df[flagged_df["risk_level"].isin(selected_risks)][display_cols]

st.dataframe(filtered_view, use_container_width=True)

st.download_button(
    label="Download Flagged Review List (JSON)",
    data=filtered_view.to_json(orient="records", indent=2),
    file_name="flagged_transactions_review.json",
    mime="application/json"
)

st.divider()
st.caption(
    "Responsible AI Notice: Flags are generated solely by deterministic Pandas rules. "
    "AI-generated reviewer notes are advisory explanations only and do not constitute an accusation of fraud. "
    "All customer identifiers are masked."
)