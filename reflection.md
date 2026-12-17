# Reflection — Suspicious Transaction Explainer

## 1. Project overview

I worked on the **Suspicious Transaction Explainer**, a Generative AI mini-project intended to help an analyst identify unusual card transactions and understand why they were flagged.

The project combines Streamlit, pandas, and the Groq API. Pandas applies the predefined transaction rules, while the language model generates neutral reviewer notes and a summary of flagged activity.

## 2. What AI did well

The language model is useful for turning structured rule results into short explanations that are easier for a reviewer to read. It can also help produce a concise paragraph describing the supplied flagged-activity information.

AI assistance was useful during development for:
- Structuring explanations and documentation.
- Drafting prompts that request neutral, factual reviewer notes.
- Organising the project workflow into understandable steps.
- Preparing a presentation outline and portfolio documentation.

These outputs still need to be checked against the project requirements and actual implementation.

## 3. Where AI can fail

AI-generated explanations can be inaccurate or include details that were not present in the transaction data. A model may also misunderstand a rule result, produce malformed output, or use wording that sounds as if the customer is guilty of fraud.

A language model should not be trusted to calculate transaction averages, totals, counts, or filters. It must not decide whether a transaction is flagged.

API requests can also fail, return empty responses, or produce output that does not follow the requested format.

## 4. Checks and safeguards

The project design addresses these risks through the following controls:

- **Pandas controls flagging:** only the predefined pandas rules can flag a transaction.
- **Unchanged flag count:** compare the flagged-row count before and after the AI step.
- **Neutral language:** reviewer notes must not accuse a customer of fraud or wrongdoing.
- **Masked identifiers:** use masked customer IDs and never include real card numbers.
- **Data minimisation:** send only the rows and columns needed by the prompt, not the complete CSV.
- **Credential protection:** load the Groq API key from Streamlit Secrets or a local `.env` file; do not hardcode or commit it.
- **Input and output validation:** handle invalid files, empty results, API errors, and invalid AI output with clear application messages.
- **Human review:** treat flags and AI notes as assistance for an analyst, not as proof of fraud.

## 5. What I learned

Through this project, I learned the importance of separating deterministic data processing from generative AI. Pandas is responsible for calculations and rule-based decisions, while the LLM is used for language generation.

I also learned that prompt design needs clear boundaries. A prompt should specify what information the model can use, what it is expected to produce, and what it must not do. Responsible AI is not only about the wording of a prompt; it also requires checks in the application code.

The project helped me understand how a Python application can combine data handling, a web interface, and an API-based language model in one workflow.

## 6. What I would do differently next time

In a future version, I would:
- Prepare a structured test plan before implementation and record every test in `test-log.md`.
- Test edge cases early, especially a customer with one transaction and a transaction exactly at a rule threshold.
- Validate the model response format before displaying it.
- Keep a clear record of the prompt before and after the required prompt improvement.
- Compare re-test results using the same test inputs.
- Improve the audit trail so a reviewer can see the original rule results alongside the AI explanation.
- Use only synthetic or authorised non-confidential transaction data.

## 7. Overall reflection

This project showed me that Generative AI is most useful when it is given a clearly limited role. In this application, pandas makes the rule-based decisions and the AI explains those decisions in plain language. Keeping that separation helps make the output more transparent and reduces the risk of AI-generated text changing the underlying results.

I also understood that a working demonstration, systematic testing, honest reporting of failures, and responsible handling of data are essential parts of an AI project—not just the generated output.

---

**Evidence to add before final submission:** Include the actual number of test cases, pass/fail results, the prompt change, and its re-test outcome from your completed test log. This reflection intentionally does not claim that those activities were completed without the corresponding evidence.
