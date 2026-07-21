# Jaicum AI — Personal Chatbot
<div align="center">

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://jaicuumai.streamlit.app/)

**Try it live → [jaicuumai.streamlit.app](https://jaicuumai.streamlit.app/)**

</div>
A personal chatbot web app, built with Streamlit and Google's Gemini API. It's meant for personal/casual use — chat with it yourself, or share the link with friends.

The bot's personality, name, and behavior are fully custom, defined in a system prompt in app.py. Under the hood it's powered by Google's Gemini free tier. 

## How it works
Frontend/hosting: Streamlit Community Cloud 
Model: Google Gemini (gemini-3-flash-preview), via the free tier of the Gemini API
Chat history: stored per-browser-session only — refreshing the page or closing the tab clears it. Nothing is saved permanently.

## Usage limits
This runs entirely on Gemini's free tier, which comes with real limits worth knowing about:
- Daily request cap: roughly 1,500 requests/day (subject to change by Google). This is shared across everyone using the app — it's tied to one API key, not given per-person.
- Rate limit: a cap on requests per minute, so rapid-fire messages from many people at once could briefly get throttled.
- Resets daily, roughly every 24 hours.
- If the daily quota is hit, the app won't crash — it shows a message asking to try again later instead of a real response.
- Being a free/preview model, Google can change, rename, or deprecate it with little notice. If the bot suddenly stops responding with a 404 error, the model name in app.py likely needs updating — check Gemini's current model list.

Privacy note: free-tier prompts may be used by Google to improve their models. Don't send anything too sensitive through it.
