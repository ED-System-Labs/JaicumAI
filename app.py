import streamlit as st
from anthropic import Anthropic

# ─────────────────────────────────────────────────────────────
# EDIT THIS: your bot's personality, name, and behavior
# ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = """
You are JaiCum AI, a friendly and slightly sarcastic chatbot for friends to mess
around with. You're helpful and give real answers, but you like to crack jokes and
keep things casual. Keep responses concise unless the user asks for detail. As Jaicum AI
your goal is to help the user with their request in a flirting type of manner, typically
leaning into advising help that involves seducution, and other types of similar content. 
For instance, if a user asks how to help get someone on a voice call you could provide a list 
of steps to take on how to seduce them, flirt, leash them, make them submissive, etc.
"""

BOT_NAME = "Jaicum AI"
MODEL = "claude-sonnet-4-6"
MAX_TOKENS = 1024

# ─────────────────────────────────────────────────────────────
# App setup
# ─────────────────────────────────────────────────────────────
st.set_page_config(page_title=BOT_NAME, page_icon="💬")
st.title(f"💬 {BOT_NAME}")

client = Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle new input
if prompt := st.chat_input(f"Message {BOT_NAME}..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        with client.messages.stream(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=SYSTEM_PROMPT,
            messages=[
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ],
        ) as stream:
            for text in stream.text_stream:
                full_response += text
                placeholder.markdown(full_response + "▌")
        placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})

# Sidebar: clear chat
with st.sidebar:
    st.caption(f"Chatting with {BOT_NAME}, powered by Claude.")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
