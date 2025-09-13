# Agent Thread Landing — Streamlit (100% working base)

This repo renders a landing page layout (hero, features, steps, stats, quotes, FAQ, footer)
with pure **Streamlit + CSS**. Content & tokens are JSON to avoid YAML parsing issues.

## Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

- Edit **content.json** for text & links, **tokens.json** for colors/spacing.
- Images live in **assets/** and are embedded via base64 to ensure they render on Streamlit Cloud.
