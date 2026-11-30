# ScamShield — Explainable AI 🛡️

A transparent message-risk analyzer for phishing/scam education. Instead of a mysterious classification, it shows every signal contributing to the risk score.

> **Scope:** educational prototype. Do not use it as the sole basis for security decisions.

## Features
- Weighted explainable risk engine
- Detects urgency, credential requests, financial lures, threats, links and payment requests
- Low / medium / high risk bands
- Zero external APIs

## Stack
Python · Flask · regex/NLP heuristics · explainable scoring

## Run
```bash
pip install -r requirements.txt
python app.py
```

## Test
`pytest -q`

## ML evolution
A natural next iteration is a TF-IDF/logistic-regression classifier with SHAP-style explanations, evaluated on a labeled phishing dataset.
