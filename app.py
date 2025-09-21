import streamlit as st
import requests
import os
from dotenv import load_dotenv

# 2. THEN add custom CSS
st.markdown("""
<style>
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .stChatInput {
        position: fixed;
        bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# 3. THEN the rest of your code
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

# Page setup
st.set_page_config(page_title="Study Buddy Chatbot", page_icon="🤖")
st.title("🤖 Study Buddy Chatbot")
st.caption("Your personal AI study assistant")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask your study question..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    url="https://openrouter.ai/api/v1/chat/completions",
                    headers={"Authorization": f"Bearer {api_key}"},
                    json={
                        "model": "meta-llama/llama-3.3-70b-instruct:free",
                        "messages": st.session_state.messages
                    }
                )
                
                if response.status_code == 200:
                    reply = response.json()['choices'][0]['message']['content']
                else:
                    reply = f"Error: {response.status_code}"
                    
            except Exception as e:
                reply = f"Error: {str(e)}"
            
            st.markdown(reply)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": reply})