# Suspicious Transaction Explainer

**Assignment:** Generative AI Mini-Project 20 (AI-20)  
**Course:** Generative AI  
**Technology stack:** Streamlit, Groq API, pandas  
**Live application:** [Open Suspicious Transaction Explainer](https://myaiportfolio44130288-lbksekfo9xf7negjccrqdq.streamlit.app/)


## Student details

- **Student name:** Moushmitha Rajesh
- **Course / Batch:** BE ECE
- **GitHub username:** Moushmitha-R

## 1. Problem statement

Unusual card transactions can be difficult to identify and review manually. This project helps an analyst identify transactions that match predefined unusual-activity rules and provides a clear, neutral explanation for each flagged transaction.

The application is a review aid. A flagged transaction is not proof of fraud or wrongdoing.

## 2. Dataset

The application accepts a CSV transaction file. The AI-20 brief specifies a sample file named `card_transactions.csv` with at least 200 rows and these columns:

| Column | Purpose |
|---|---|
| `txn_id` | Unique transaction identifier |
| `customer_id` | Masked customer identifier |
| `timestamp` | Transaction date and time |
| `amount` | Transaction amount in INR |
| `merchant_category` | Category such as Grocery, Travel, or Electronics |
| `city` | City where the transaction occurred |
| `home_city` | Customer's home city |

**Dataset source used in this implementation:** [Enter the actual source: synthetic data / public dataset and URL].  
If the data is synthetic, state that clearly. Do not describe it as public data unless it came from a public source.

## 3. How the application works

1. The analyst uploads a CSV through the Streamlit interface.
2. The application validates the input and displays a data preview.
3. **Pandas applies the detection rules**:
   - Transaction amount is greater than five times that customer's average transaction amount.
   - Transaction city differs from the customer's home city.
   - Transaction occurs at night, according to the time window implemented in the code.
4. A risk level (Low, Medium, or High) is assigned based on the number of rules triggered, using the thresholds defined in the application.
5. The relevant flagged transaction details and triggered rules are sent to the Groq API.
6. The language model generates a neutral reviewer note. It may explain a flag, but it must not create or remove a flag.
7. The application displays the flagged transactions, reviewer notes, risk levels, and daily flagged-activity summary. The review list can be filtered and downloaded if enabled in the application.

### Critical control

The pandas rule results are authoritative. The AI is used only for explanation and summarisation. The number of flagged rows must remain identical before and after the AI explanation step.

## 4. AI prompt/workflow

The following describes the intended prompt responsibilities. Replace the examples with the exact prompts stored in your project's `prompts/` folder if their wording differs.

### Reviewer-note prompt

```text
You are assisting a transaction reviewer. Explain only the rules already
marked as triggered for this transaction. Use neutral, factual language.
Do not accuse the customer of fraud or wrongdoing. Do not add or remove
flags, infer facts that are not provided, or change the risk level.
Return a short reviewer note suitable for a human analyst.
```

### Daily-summary prompt

```text
Write one concise paragraph summarising the supplied flagged-activity
information. Use only the supplied facts. Keep the wording neutral and
do not claim that suspicious activity proves fraud. Do not recalculate
counts, totals, averages, or filters; those values are calculated by pandas.
```

### Model

- **Provider:** Groq API
- **Model name / ID:** [Enter the exact model ID configured in your code]

Do not guess the model name. Check the model ID passed in the Groq API call.

## 5. Implementation and security

- **Interface:** Streamlit (`app.py`)
- **Data processing and rule calculations:** pandas
- **Language-model access:** Groq API
- **Dependencies:** `requirements.txt`
- **API key:** Read from Streamlit Secrets or a local `.env` file. The key must not be hardcoded or committed to GitHub.
- **Prompt/data minimisation:** Send only the transaction fields required for the explanation; do not send the entire CSV.
- **Input handling:** Validate required columns and handle empty or invalid files.
- **Error handling:** Display clear messages for API failures, empty results, or invalid AI responses.

## 6. Testing

The AI-20 brief requires at least 10 test inputs, including:
- A customer with only one transaction.
- A transaction exactly at a rule threshold.
- Valid and invalid CSV inputs.
- Cases that trigger individual rules and combinations of rules.
- API/error and empty-result cases where practical.

| Test evidence | Result |
|---|---|
| Number of test cases executed | [Enter actual number; requirement is at least 10] |
| Passed | [Enter actual count] |
| Failed | [Enter actual count] |
| Flag count before AI step | [Enter measured count] |
| Flag count after AI step | [Enter measured count] |
| Flag-count invariant maintained? | [Pass/Fail, based on measured result] |

Detailed case-by-case results should be recorded in `test-log.md`. Do not fill this table with assumed results.

## 7. Improvement and re-test

The assignment requires one prompt change followed by a re-test. Record:

- **Original prompt issue observed:** [Describe the actual issue.]
- **One prompt change made:** [Describe the single change.]
- **Re-test inputs:** [List the cases re-tested.]
- **Result:** [State whether the change helped, did not help, or had mixed results, supported by the test log.]

The prompt change must not alter pandas detection rules or the number of flagged rows.

## 8. Responsible AI

- A flag indicates that a predefined rule matched; it does not establish fraud.
- Reviewer notes must be neutral and must not accuse customers.
- Use masked customer IDs only. Never use real card numbers.
- Use synthetic or otherwise authorised, non-confidential data.
- Keep API credentials out of source code and version control.
- Limit the data sent to the model to the fields needed for the task.
- Treat AI-generated text as a reviewer aid and verify it against the original transaction and triggered rules.
- Handle hallucinated, malformed, or incomplete AI output without changing the pandas-generated flags.

## 9. Skills demonstrated

- Python data handling with pandas
- CSV validation and tabular data processing
- Rule-based anomaly flagging
- Streamlit application development
- Calling a large language model through the Groq API
- Prompt design for neutral, constrained explanations
- Testing, error handling, and responsible AI practices
- Deploying a Streamlit application

## 10. Live demo

[Launch the Suspicious Transaction Explainer](https://myaiportfolio44130288-lbksekfo9xf7negjccrqdq.streamlit.app/)

For a demonstration, upload the sample CSV, inspect the preview, review the pandas-generated flags and AI notes, filter by risk level, and download the review list if the deployed version provides that feature.

## 11. Repository contents

Update these links to match the actual folder and file names in your GitHub repository.

- [`1-prompt-templates/`](1-prompt-templates/) — prompt examples and measured results
- [`2-ai-coding/`](2-ai-coding/) — AI-assisted code, bug, fix, and explanation
- [`3-productivity/`](3-productivity/) — productivity samples (summary, email, and slide outline)
- [`4-ai-mini-project/`](4-ai-mini-project/) — project source, prompts, sample data, and test evidence
- [`5-reflection.md`](5-reflection.md) — learning reflection

---
*Prepared for the T.I.M.E. Generative AI Student Deliverables and GitHub Portfolio.*
