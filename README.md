<div align="center">
  <a href="https://jaicuumai.streamlit.app/">
    <img src="https://img.shields.io/badge/💬_Jaicum_AI-Launch_Now-FF4B8E?style=for-the-badge&logo=streamlit&logoColor=white" alt="Jaicum AI">
  </a>
</div>

# Jaicum AI — Personal Chatbot & Local AI Bridge

A personal AI chatbot built with Streamlit, Python, and Google's Gemini API. JaicumAI is intended for personal and casual use, whether you want to chat with it yourself, share it with friends, or integrate it into compatible games and applications.

The bot's personality, name, and behavior are fully customizable through a separate system_prompt.txt file. 

JaicumAI also includes a standalone local OpenAI-compatible API bridge, allowing external applications to use the same AI model and custom personality without relying on the hosted Streamlit website. This includes, in example, support for Bongo Waifu on Steam, with the potential for additional game and application integrations in the future.

## Features
- Custom Jaicum personality and behavior
- Streaming AI responses
- Browser-local conversation history
- Clear conversation button
- Separate `system_prompt.txt` for easier personality editing
- Local OpenAI-compatible API bridge
- Bongo Waifu (Steam) AI integration
- Support for compatible external AI applications
- Windows one-click bridge launcher
- Shared personality and model configuration
- Persistent local API authentication support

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

## Local AI Bridge & External Integrations

JaicumAI can now be used outside of its Streamlit web application through a standalone local API bridge. This allows compatible games, desktop applications, and other software to interact with Jaicum using an OpenAI-compatible API.

The bridge was initially developed and successfully tested with **Bongo Waifu** on Steam, allowing the game to generate dialogue using Jaicum's custom personality and Google Gemini.

### Bridge Features
- Uses the existing `system_prompt.txt` personality.
- Automatically reads the configured Gemini model from `jaicumai.py`.
- Supports custom project directory paths.
- Runs independently of the hosted Streamlit application.
- Supports streaming and non-streaming API responses.
- Requires no additional Python packages.
- Uses separate local API authentication.
- Supports persistent authentication between launches.

### Running the Bridge

Python 3.11 or newer and a valid Gemini API key are required.

From within the JaicumAI project directory, run:

```bash
python jaicum_bridge.py --project .
```

If using the `jaicum` Conda environment, activate it first:

```bash
conda activate jaicum
```

Alternatively, Windows users can double-click `launch_bridge.bat` to automatically activate the environment and launch the bridge.

The provided BAT launcher assumes Miniconda is installed in its standard user directory and an environment named `jaicum` exists. Users with different installations may need to adjust the launcher.

The bridge can also be run from outside the project directory:

```bash
python jaicum_bridge.py
```

You will be prompted to provide the path to your JaicumAI project folder.

### Connecting Bongo Waifu

Once the bridge is running, open Bongo Waifu's AI settings and configure the following:

| Setting | Value |
| --- | --- |
| AI Connection | API |
| Provider | Custom / OpenAI-compatible |
| Base URL | `http://127.0.0.1:8000/v1` |
| API Key | Local bridge key displayed in the terminal |
| Model | `jaicum-ai` |

Refresh the model list, select `jaicum-ai`, and use **Talk Now** to test the connection.

The bridge must remain running while the game is using it.

### Security & Privacy

- The bridge server is restricted to localhost (`127.0.0.1`).
- Gemini API credentials are loaded at runtime and are not hardcoded.
- Gemini credentials do not need to be entered into connected games or applications.
- The bridge does not save conversation history.
- Game conversation history is separate from the hosted Streamlit chatbot.
- Game messages and Jaicum's system prompt are sent to Google's Gemini API.
- API requests may share the same Gemini quota as the web application when using the same API project.

### External Application Compatibility

Although initially developed for Bongo Waifu, the bridge may also be used with other applications that support custom OpenAI-compatible API endpoints.

Compatibility with every application or OpenAI API feature is not guaranteed. Additional integrations may be supported in future updates.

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
*This list is in no specific order*
- Additional AI providers
- Selectable AI models / "brainpower"
- Provider switching or fallback
- Additional Jaicum customization

## License
See the LICENSE file for license information.