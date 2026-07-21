# Your Chatbot

A personal chatbot built with Streamlit and Claude, ready to share with friends via a link.

## 1. Run it locally

```bash
# Create and activate an environment
conda create -n chatbot python=3.11
conda activate chatbot

# Install dependencies
pip install -r requirements.txt

# Add your API key
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# then edit .streamlit/secrets.toml and paste in your real key
# get a key at https://console.anthropic.com/settings/keys

# Run
streamlit run app.py
```

Your app opens at `http://localhost:8501`.

## 2. Customize the personality

Open `app.py` and edit the `SYSTEM_PROMPT` and `BOT_NAME` near the top of the file.
This is the entire "personality" of your bot — its name, tone, quirks, and what
it will/won't talk about. Nothing else needs to change to reskin the bot.

## 3. Deploy so friends can use it

1. Push this folder to a **public or private GitHub repo**
   (make sure `.streamlit/secrets.toml` is NOT included — `.gitignore` already
   excludes it, but double check before pushing)
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub
3. Click "New app", pick your repo, branch, and `app.py` as the main file
4. Before deploying, click "Advanced settings" → "Secrets" and paste in:
   ```toml
   ANTHROPIC_API_KEY = "your-real-key"
   ```
5. Deploy. You'll get a `https://<something>.streamlit.app` link — share that
   with friends.

## Notes on cost

Every message sent by anyone using your link is billed to your API key.
There's no rate limiting or access control in this version — keep an eye on
usage at [console.anthropic.com](https://console.anthropic.com), and consider
adding a simple password gate or per-user rate limit later if the bill grows
or the link spreads further than intended.
