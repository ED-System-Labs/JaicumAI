# Your Chatbot

A personal chatbot built with Streamlit and Google's free Gemini API, ready to
share with friends via a link — no server, no bill.

## 1. Get a free API key

1. Go to https://aistudio.google.com/apikey
2. Sign in with a Google account (no credit card needed)
3. Click "Create API key" and copy it

This gives you a daily-refreshing free quota (currently ~1,500 requests/day,
shared across everyone who uses your app) on Gemini 2.5 Flash.

## 2. Run it locally

```bash
# Create and activate an environment
conda create -n chatbot python=3.11
conda activate chatbot

# Install dependencies
pip install -r requirements.txt

# Add your API key
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# then edit .streamlit/secrets.toml and paste in your real key

# Run
streamlit run app.py
```

Your app opens at `http://localhost:8501`.

## 3. Customize the personality

Open `app.py` and edit the `SYSTEM_PROMPT` and `BOT_NAME` near the top of the
file. This is the entire "personality" of your bot — its name, tone, quirks,
and what it will/won't talk about. Nothing else needs to change to reskin it.

## 4. Deploy so friends can use it — for free

1. Push this folder to a GitHub repo
   (make sure `.streamlit/secrets.toml` is NOT included — `.gitignore` already
   excludes it, but double check before pushing)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click "New app", pick your repo, branch, and `app.py` as the main file
4. Before deploying, click "Advanced settings" → "Secrets" and paste in:
   ```toml
   GEMINI_API_KEY = "your-real-key"
   ```
5. Deploy. You'll get a `https://<something>.streamlit.app` link — share that
   with friends.

Streamlit Community Cloud hosting is free, and the Gemini free tier has no
credit card attached, so there's nothing to bill — ever, unless you later
choose to upgrade for higher limits.

## Good to know

- **The daily quota is shared**, not per-friend. It's tied to your one API
  key/project, refreshes roughly every 24 hours, and comfortably covers casual
  use among a handful of people. If it's ever exhausted for the day, the app
  will show a friendly error instead of crashing — people just try again later.
- **Free-tier prompts may be used by Google to improve their models.** Don't
  put anything sensitive through it. If that ever matters, Google's paid tier
  removes this, but that reintroduces cost.
- Quotas and terms for free API tiers can change — check current limits at
  https://ai.google.dev/gemini-api/docs/rate-limits if something seems off.
