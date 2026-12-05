# Пловдив ни свързва | Plovdiv Connects

A simple bilingual (Bulgarian/English) Streamlit holiday story and connection-card game for visitors and residents of Plovdiv, inspired by Kapana Christmas Market.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository and upload `app.py`, `requirements.txt`, `README.md`, and the `assets/` folder.
2. Open https://share.streamlit.io/ and sign in with GitHub.
3. Choose **Create app**, select the repository, branch, and `app.py`.
4. Deploy. The app uses relative paths, so keep the `assets` folder beside `app.py`.

## Included assets

- Kapana Christmas Market poster
- Kapana market photo
- Plovdiv aerial winter photo
- Uploaded holiday video

The story characters and events are fictional and are clearly labelled as such in the app. Challenge completion and typed wishes are held in the current browser session only; they are not saved to a database.
