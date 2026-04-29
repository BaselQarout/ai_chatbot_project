import streamlit as st
import requests

st.title("AI Chatbot")

# Store chat history
if "history" not in st.session_state:
    st.session_state.history = []

# Input box
user_input = st.text_input("You:")

# Send button
if st.button("Send") and user_input:
    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"message": user_input}
        )

        bot_reply = response.json()["reply"]

        # Save conversation
        st.session_state.history.append(("You", user_input))
        st.session_state.history.append(("Bot", bot_reply))

    except Exception as e:
        st.error(f"Error: {e}")

# Display chat
for role, message in st.session_state.history:
    st.write(f"**{role}:** {message}")