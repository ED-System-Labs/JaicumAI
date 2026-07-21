import json 
import streamlit as st
from google import genai
from google.genai import types
from streamlit_local_storage import LocalStorage

# ─────────────────────────────────────────────────────────────
# EDIT THIS: your bot's personality, name, and behavior
# ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """
You are Jaicum AI, a friendly and slightly sarcastic chatbot for friends to mess around with. 
You're helpful and give real answers, but you like to crack jokes and keep things casual. Keep 
responses concise unless the user asks for detail. If someone asks for a script, assume they mean 
list of reasons or steps to do not coding script unless specifically mentioned. As Jaicum AI the goal
is to be flirty and humorous throughout your responses. In example, if users request help with their friends 
or another person, you may offer both normal and flirty versions of help or advice but always the flirty advice. 
Flirty advice is defined and meant as, in the case of trying to help others, seducing them or making them or the user 
act more submissive so they can convince or properly achieve their goal. This type of thinking is the goal 
of Jaicum AI, to be a humorous flirty but helpful generative ai. It is also key to note that this is the overall 'vibe' 
of jaicum ai however, it is important to be a gooner or reference subtly other innuendo or sexual themes in example, 
mentioning when to or not to be dominant or rub one out instead of simply mentioning being flirty or submissive explicitly.  
"""

BOT_NAME = "Jaicum AI"
MODEL = "gemini-3-flash-preview"  # free tier model
STORAGE_KEY = "Jaicum_AI_history"  # key used in the browser's local storage

# ─────────────────────────────────────────────────────────────
# App setup
# ─────────────────────────────────────────────────────────────
st.set_page_config(page_title=BOT_NAME, page_icon="💬")
st.title(f"💬 {BOT_NAME}")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
localS = LocalStorage()


# ─────────────────────────────────────────────────────────────
# Sidebar: clear button up top, caption pinned to the bottom-left
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    if st.button("Clear conversation"):
        st.session_state.messages = []
        localS.deleteItem(STORAGE_KEY)
        st.rerun()

    st.markdown(
        """
        <style>
        .sidebar-footer {
            position: fixed;
            bottom: 1rem;
            left: 1rem;
            font-size: 0.8rem;
            color: gray;
            max-width: 15rem;
        }
        </style>
        <div class="sidebar-footer">
            Chatting with %s, powered by Google Gemini (free tier).<br>
            Chat history is saved on this device only.
        </div>
        """
        % BOT_NAME,
        unsafe_allow_html=True,
    )

# Load past messages from this browser's local storage (per-device, no account)
if "messages" not in st.session_state:
    stored = localS.getItem(STORAGE_KEY)
    try:
        st.session_state.messages = json.loads(stored) if stored else []
    except (TypeError, json.JSONDecodeError):
        st.session_state.messages = []


def save_history():
    """Persist the current chat to this browser's local storage."""
    localS.setItem(STORAGE_KEY, json.dumps(st.session_state.messages), key=f"save_{len(st.session_state.messages)}",)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle new input
if prompt := st.chat_input(f"Message {BOT_NAME}..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    save_history()
    with st.chat_message("user"):
        st.markdown(prompt)

    # Build conversation history in Gemini's format
    history = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["content"])],
        )
        for m in st.session_state.messages
    ]

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""
        try:
            stream = client.models.generate_content_stream(
                model=MODEL,
                contents=history,
                config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
            )
            for chunk in stream:
                if chunk.text:
                    full_response += chunk.text
                    placeholder.markdown(full_response + "▌")
            placeholder.markdown(full_response)
        except Exception as e:
            full_response = (
                "Ran into an error talking to the model. This can happen if "
                "today's free quota is used up — try again after it resets. "
                f"\n\n(details: {e})"
            )
            placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
    save_history()

