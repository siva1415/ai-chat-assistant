import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# Load env variables
load_dotenv()

# Streamlit page settings
st.set_page_config(page_title="AI Assistant", page_icon="🤖", layout="wide")

# Load External CSS
def load_css():
    if os.path.exists("styles.css"):
        with open("styles.css", "r", encoding="utf-8") as css_file:
            st.markdown(f"<style>{css_file.read()}</style>", unsafe_allow_html=True)

load_css()

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialize LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a smart and friendly AI assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("user", "{input}")
])

output_parser = StrOutputParser()
chain = prompt | llm | output_parser

# Header Branding + Logo
logo_path = "logo_ai.png"  # ensure your AI logo image is in same folder

col1, col2 = st.columns([1, 4])
with col1:
    if os.path.exists(logo_path):
        st.image(logo_path, width=70)
    else:
        st.markdown("🤖")  # fallback

with col2:
    st.markdown("""
        <h1 style='margin-bottom:0;'>AI ASSISTANT</h1>
        <p style='margin-top:-8px;'>Powered by Groq + LangChain</p>
    """, unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# Avatar Images
USER_AVATAR = "https://cdn-icons-png.flaticon.com/512/219/219986.png"
BOT_AVATAR = "https://cdn-icons-png.flaticon.com/512/4712/4712109.png"


# Display Chat Messages
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for msg in st.session_state.messages:
    avatar = USER_AVATAR if msg["role"] == "user" else BOT_AVATAR
    bubble_class = "user-msg" if msg["role"] == "user" else "bot-msg"

    st.markdown(
        f"""
        <div class="msg-row">
            <img src="{avatar}" class="avatar">
            <div class="{bubble_class}">{msg["content"]}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("</div>", unsafe_allow_html=True)


# Input Box (Send on Enter)
with st.form("user_input_form", clear_on_submit=True):
    user_input = st.text_input("", placeholder="Ask me anything...", label_visibility="collapsed")
    send_btn = st.form_submit_button("Send")

if send_btn and user_input.strip():
    user_input = user_input.strip()

    # Add user message to UI history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Create chat memory for prompt
    history = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages
        if m["role"] != "system"
    ]

    # Typing placeholder
    typing = st.empty()
    typing.markdown(
        f"""
        <div class="msg-row">
            <img src="{BOT_AVATAR}" class="avatar">
            <div class="bot-msg typing">Typing...</div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Ask model
    response = chain.invoke({
        "history": history,
        "input": user_input
    })

    typing.empty()

    # Append bot reply
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()


# Clear chat
if st.button("🧹 Clear Chat"):
    st.session_state.messages = []
    st.rerun()
