# Productivity Samples — Suspicious Transaction Explainer

This document contains the three productivity samples required by the T.I.M.E. Generative AI Student Deliverables Guide: one summary, one email, and one slide outline. Each sample includes a verification note.

---

## 1. AI-generated project summary

### Suspicious Transaction Explainer — Project Summary

The Suspicious Transaction Explainer is a Generative AI mini-project designed to help analysts review unusual card transactions. The application uses Streamlit for the user interface, pandas for data processing, and the Groq API for AI-generated explanations.

An analyst uploads a CSV file containing transaction details such as transaction ID, masked customer ID, timestamp, amount, merchant category, transaction city, and home city. After validating the file, pandas applies three predefined rules: a transaction amount greater than five times the customer's average, a transaction city different from the home city, and a purchase made at night. The application identifies the transactions that match one or more rules and assigns a risk level according to the number of triggered rules.

The Groq-powered language model then generates a short, neutral reviewer note for each flagged transaction and a paragraph summarising the day's flagged activity. The AI is restricted to explaining the results; it must not add or remove flags. All counts, totals, averages, and filters remain the responsibility of pandas. The application is intended to support human review, not to declare that a customer has committed fraud.

**What I verified**
- The project brief specifies Streamlit, Groq API, and pandas as the technology stack.
- The three detection conditions and the AI's restricted explanatory role match the AI-20 assignment brief.
- The dataset column descriptions match the assignment brief.
- The exact implementation details, model ID, dataset origin, and measured test outcomes must be checked against the source code and test log before final submission.

---

## 2. Email draft

**Subject: Submission of AI-20 Mini-Project — Suspicious Transaction Explainer**

Dear Sir/Madam,

I am submitting my Generative AI Mini-Project 20, titled **“Suspicious Transaction Explainer.”**

The project uses Streamlit for the application interface, pandas for transaction processing and rule-based flagging, and the Groq API to generate neutral reviewer notes and a summary of flagged activity.

The application checks for transactions that meet the specified amount, location, and night-time rules. The AI component is limited to explaining the pandas-generated results and does not determine or modify which transactions are flagged.

Live application:  
https://myaiportfolio44130288-lbksekfo9xf7negjccrqdq.streamlit.app/

I have prepared the project documentation and portfolio files in accordance with the student deliverables guide. The test results and prompt-improvement evidence are included in the project documentation.

Thank you.

Regards,  
[Your Name]  
[Course / Batch]

**What I verified**
- The project title and technology stack are taken from the AI-20 assignment brief.
- The live application URL is the link supplied for this project.
- The email does not claim a particular number of successful tests or a completed improvement outcome. Before sending, confirm that the referenced test log and improvement evidence are actually present in the repository.

---

## 3. Presentation slide outline

### Slide 1 — Title
**Suspicious Transaction Explainer**
- Generative AI Mini-Project 20 (AI-20)
- Technology: Streamlit, Groq API, pandas
- Student name, course, and batch

### Slide 2 — Problem statement
- Reviewing large transaction datasets manually can take time.
- Unusual transactions need to be identified for further review.
- A rule-based process can highlight transactions that match defined conditions.
- A neutral explanation can help an analyst understand why a transaction was flagged.

### Slide 3 — Objective
- Accept a transaction CSV file.
- Identify unusual transactions using predefined rules.
- Generate neutral AI reviewer notes for flagged rows.
- Present a summary and reviewable output to the analyst.

### Slide 4 — Dataset
Show the dataset columns:
- `txn_id`
- `customer_id`
- `timestamp`
- `amount`
- `merchant_category`
- `city`
- `home_city`

Mention whether the dataset is synthetic or public, and provide its actual source.

### Slide 5 — Technology stack
- **Streamlit:** user interface and CSV upload.
- **Pandas:** validation, calculations, filtering, and rule-based flagging.
- **Groq API:** AI-generated reviewer notes and daily summary.
- **Python:** application logic.

### Slide 6 — Detection rules
Pandas flags a transaction when one or more of these conditions are met:
1. Amount is greater than five times the customer's average transaction amount.
2. Transaction city differs from home city.
3. Transaction takes place at night.

Explain the exact night-time interval and risk-level thresholds used by the implementation.

### Slide 7 — AI workflow and responsible boundary
- Pandas decides which transactions are flagged.
- Only the required transaction details and triggered rules are passed to the AI.
- The AI writes a neutral reviewer note and a daily summary.
- The AI cannot add or remove flags.
- Flagged-row count before and after the AI step must be identical.

### Slide 8 — Application demonstration
Demonstrate:
- CSV upload and preview.
- Flagged transaction table.
- Triggered rules, risk level, and reviewer note.
- Risk-level filtering.
- Download option, if available in the deployed application.

### Slide 9 — Testing and improvement
- Present the actual test cases and pass/fail counts from `test-log.md`.
- Include the single prompt change made.
- Compare the original and re-test outputs.
- Report honestly whether the change improved the result.
- Show the before/after AI flag counts.

### Slide 10 — Conclusion and future scope
- The project combines deterministic pandas rules with AI-generated explanations.
- It helps organise unusual transactions for human review.
- Possible future work: more configurable rules, richer audit logs, and additional validation scenarios.

**What I verified**
- The slide sequence covers the problem, solution workflow, working demo, testing, improvement, and responsible AI elements required by the student guide.
- The detection conditions and AI boundary are based on the AI-20 project brief.
- Add screenshots and actual test evidence from the running application; do not use illustrative or invented outputs as if they were real test results.
