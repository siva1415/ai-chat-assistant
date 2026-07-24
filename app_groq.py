import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

# Load env variables
load_dotenv()

# Set up Streamlit page configuration
st.set_page_config(page_title="AI Chat Assistant", page_icon="💬")
st.title("AI Chat Assistant (Powered by Groq)")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a helpful AI assistant.")
    ]

# Initialize Groq LLM (replace with your actual Groq API key or use st.secrets)
# For demonstration, we assume GROQ_API_KEY is an environment variable or in .streamlit/secrets.toml
try:
    llm = ChatGroq(temperature=0.7, model_name="llama-3.3-70b-versatile") # Or other available Groq models
except Exception as e:
    st.error(f"Error initializing Groq: {e}. Ensure your GROQ_API_KEY is set.")
    st.stop()


# Display chat messages from history on app rerun
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)
    elif isinstance(message, SystemMessage):
        # System messages are not displayed directly in the chat UI
        pass

# React to user input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to chat history
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get assistant response from Groq
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm.invoke(st.session_state.messages)
            st.markdown(response.content)
            # Add assistant response to chat history
            st.session_state.messages.append(AIMessage(content=response.content))