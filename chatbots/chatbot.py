import streamlit as st
import requests

# Load API key from Streamlit secrets
API_KEY = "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"

# Constants
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openai/gpt-3.5-turbo"

# Page configuration
st.set_page_config(page_title="💬 AI Chatbot", layout="wide")

# Sidebar with info
with st.sidebar:
    st.title("🤖 AI Chatbot")
    st.markdown("""
    Welcome to your AI-powered assistant!

    - 💡 Model: GPT-3.5 via OpenRouter  
    - 🌐 API from [openrouter.ai](https://openrouter.ai)  
    - 🧠 Ask anything — tech, travel, help, and more!

    ---
    Developed with ❤️ using Streamlit
    """)

# Main title
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>AI Chatbot</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: grey;'>Powered by OpenRouter and Streamlit</p>", unsafe_allow_html=True)
st.markdown("---")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": "You are a helpful assistant."}]

# User input
with st.container():
    user_input = st.text_input("Type your message:", key="user_input")

# Chat logic
if user_input:
    # Append user input
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Call OpenRouter API
    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",  # Replace with your Streamlit URL if hosted
            "X-Title": "Styled Chatbot",
        },
        json={
            "model": MODEL,
            "messages": st.session_state.messages,
        }
    )

    if response.status_code == 200:
        reply = response.json()["choices"][0]["message"]["content"]
        st.session_state.messages.append({"role": "assistant", "content": reply})
    else:
        st.error(f"API Error: {response.status_code}\n{response.text}")

# Display chat history
st.markdown("### 🧾 Chat History")
chat_container = st.container()
with chat_container:
    for msg in st.session_state.messages[1:]:  # Skip system message
        if msg["role"] == "user":
            st.markdown(
                f"<div style='background-color:#e6f7ff;color:black;padding:10px;border-radius:10px;margin:5px 0'><b>You:</b><br>{msg['content']}</div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"<div style='background-color:#f9f9f9;color:black;padding:10px;border-radius:10px;margin:5px 0'><b>Bot:</b><br>{msg['content']}</div>",
                unsafe_allow_html=True
            )

# Footer
st.markdown("---")
st.markdown("<p style='text-align:center;color:gray'>© 2025 Your Chatbot with ❤️</p>", unsafe_allow_html=True)
