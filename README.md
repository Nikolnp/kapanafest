# Пловдив ни свързва | Plovdiv Connects

A bilingual Bulgarian/English holiday story and connection-card game for Plovdiv, inspired by Kapana Christmas Market.

## Recommended GitHub repository layout

Upload the **contents of this project directly into the repository root**. Do not upload the enclosing `plovdiv_kapana_holiday_game` folder.

```text
your-repository/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── .streamlit/
│   └── secrets.toml.example
├── assets/
│   ├── kapana_poster.png
│   ├── kapana_market.webp
│   ├── plovdiv_aerial.webp
│   └── holiday_video.mp4
└── data/
    └── wishes.json
```

This is the recommended structure: the Streamlit entry point and dependency file are at the root, while media and public data are grouped in `assets/` and `data/`. The app uses paths relative to `app.py`, so it works from the repository root and does not need path changes.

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

## Configure public wish storage in GitHub

The app appends anonymous wishes to `wishes.json` using the GitHub Contents API.

1. Create a fine-grained personal access token in GitHub.
2. Restrict it to this repository only.
3. Grant **Contents: Read and write** permission.
4. In Streamlit Community Cloud, open the app's **Settings → Secrets** and add:

```toml
GITHUB_TOKEN = "YOUR_FINE_GRAINED_TOKEN"
GITHUB_REPO = "nikolnp/kapanafest"
GITHUB_BRANCH = "main"
GITHUB_WISHES_PATH = "wishes.json"
```

Never commit a real token to GitHub. Keep it only in Streamlit Secrets. The included `.streamlit/secrets.toml.example` is a template, not a place to store a real token.

### Public-data notice

If the repository is public, every wish committed to `wishes.json` is publicly readable. The app asks people not to submit names, contact details, or sensitive information. Review submissions and moderate the file when needed. This simple implementation does not provide spam protection or a moderation queue.

## Project and licence

This is an open-source community project. The source code is released under the MIT License. Public repository content can be viewed by anyone; that does not mean contributors waive copyright in their own submissions.

Official website: https://kapana.eu/
