<div align="center">
  <a href="https://vzvjoawdxgqcmdw97xtbzr.streamlit.app/">
    <img src="https://img.shields.io/badge/💬_Jaicum_AI-Launch_Now-FF4B8E?style=for-the-badge&logo=streamlit&logoColor=white" alt="Jaicum AI">
  </a>
</div>

# Jaicum AI — Personal Chatbot
A personal chatbot web app, built with Streamlit and Google's Gemini API. It's meant for personal/casual use or to chat with it yourself, or share the link with friends.

The bot's personality, name, and behavior are fully custom. Jaicum's system prompt is defined in a text file which is read and utilized by jaicumai.py. Under the hood it's powered by Google's Gemini free tier. 

## Features
- Custom Jaicum personality and behavior
- Streaming AI responses
- Browser-local conversation history
- Clear conversation button
- Separate `system_prompt.txt` for easier personality editing

## How it works
- Frontend/hosting: Streamlit Community Cloud 
- Model: Google Gemini (gemini-3-flash-preview), via the free tier of the Gemini API
- System prompt: stored seperately in `system_prompt.txt` and loaded via `jaicumai.py`
- Chat history: stored locally in the user's browser using browser local storage. Conversations can persist across refreshes and browser restarts until the user clears the conversation or browser storage.

## Run your own copy
If you want to customize Jaicum for yourself, you can fork or clone this repository, edit `system_prompt.txt`, provide your own Gemini API key through Streamlit Secrets, and run or deploy your own version.
- Make sure the required packages listed in `requirements.txt` are installed using whatever Python environment or package-management setup you prefer.
- You can then run or test your version with something like: `streamlit run jaicumai.py`
- Your Gemini API key should be stored in: `.streamlit/secrets.toml`
- That file should never be committed to GitHub. Using a `.gitignore` file to exclude `.streamlit/secrets.toml` is strongly recommended.

## Usage limits
This runs entirely on Gemini's free tier, which comes with real limits worth knowing about:
- Daily request cap: roughly 1,500 requests/day (subject to change by Google). This is shared across everyone using the app — it's tied to one API key, not given per-person.
- Rate limit: a cap on requests per minute, so rapid-fire messages from many people at once could briefly get throttled.
- Resets daily, roughly every 24 hours.
- If the daily quota is hit, the app won't crash — it shows a message asking to try again later instead of a real response.
- Being a free/preview model, Google can change, rename, or deprecate it with little notice. If the bot suddenly stops responding with a 404 error, the model name in app.py likely needs updating — check Gemini's current model list.

## Privacy 
Free-tier prompts may be used by Google to improve their models. Don't send any content that may be too sensitive through it.

## Roadmap
- Additional AI providers
- Selectable AI models / "brainpower"
- Provider switching or fallback
- Additional Jaicum customization

## License
See the LICENSE file for license information.