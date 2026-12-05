# Пловдив ни свързва | Plovdiv Connects

A bilingual (Bulgarian/English) Streamlit holiday story and connection-card game for residents and visitors of Plovdiv, inspired by Kapana Christmas Market.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Upload `app.py`, `requirements.txt`, `README.md`, `LICENSE`, `data/wishes.json`, `.streamlit/secrets.toml.example`, and the complete `assets/` folder to a GitHub repository.
2. In GitHub, create a **fine-grained personal access token** restricted to this repository, with **Contents: Read and write** permission.
3. In Streamlit Community Cloud, open the app's **Settings → Secrets** and add:

   ```toml
   GITHUB_TOKEN = "YOUR_FINE_GRAINED_GITHUB_TOKEN"
   GITHUB_REPO = "YOUR_GITHUB_USERNAME/YOUR_REPOSITORY"
   GITHUB_BRANCH = "main"
   GITHUB_WISHES_PATH = "data/wishes.json"
   ```

4. Deploy the app. Each submitted wish is appended to `data/wishes.json` through the GitHub Contents API and creates a repository commit.

**Important privacy notice:** The wishes file is in the repository. If the repository is public, every saved wish is publicly readable. The app does not ask for a name or email. Tell visitors not to include personal or sensitive information. Do not expose the GitHub token in code, commits, screenshots or the public repository; store it only in Streamlit Secrets.

## Included media

- Kapana Christmas Market poster
- Kapana market photo
- Plovdiv aerial photo
- Uploaded holiday video

The story characters and events are fictional. Challenge progress is held in the visitor's session. Wishes are stored in the configured GitHub repository.
