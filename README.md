# Пловдив ни свързва | Plovdiv Connects

A bilingual Bulgarian/English holiday story and connection-card game for Plovdiv, inspired by Kapana Christmas Market.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository.
2. Upload the **contents** of this ZIP directly to the repository root.
3. In Streamlit Community Cloud, select **Create app**.
4. Choose your repository, branch (usually `main`), and set **Main file path** to `app.py`.
5. Add the GitHub secrets described below, then deploy.

Never commit a real token to GitHub. Keep it only in Streamlit Secrets. The included `.streamlit/secrets.toml.example` is a template, not a place to store a real token.

### Public-data notice

If the repository is public, every wish committed to `wishes.json` is publicly readable. The app asks people not to submit names, contact details, or sensitive information. Review submissions and moderate the file when needed. This simple implementation does not provide spam protection or a moderation queue.

## Project and licence

This is an open-source community project. The source code is released under the MIT License. Public repository content can be viewed by anyone; that does not mean contributors waive copyright in their own submissions.

Official website: https://kapana.eu/
