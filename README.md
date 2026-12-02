# 🛡️ PromptGuard — AI Security Scanner
A dark and pastel-pink defensive AI security learning dashboard built with Python and Streamlit.

## Features
- Explainable weighted rule-based prompt inspection
- Risk levels and matched signals
- Session-only scan metadata history, charts and CSV export
- Illustrative evaluation with accuracy, precision, recall and error counts

## Run on Windows (CMD)
```cmd
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m unittest -v
.venv\Scripts\python.exe -m streamlit run app.py
```
Python 3.11 recommended. No API keys required.

## Deployment
Push the files to a GitHub repository and deploy `app.py` from `main` on Streamlit Community Cloud (https://share.streamlit.io). Select Python 3.11 if available.

## Limitations and privacy
This is a heuristic prototype, not a trained ML model or a production security filter. Scores are not probabilities. The tiny hand-written example set is not an independent benchmark. Inputs are never executed or sent to an LLM. Hosted input reaches the app server; do not submit sensitive information. History is session-only and contains metadata, not prompt text, although widget state may retain input.

## Author
Hatsuri002 · Educational portfolio project
