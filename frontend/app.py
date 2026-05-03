import streamlit as st
import requests

st.title("AI Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []


def show_message(role: str, message: str):
    if role == "user":
        alignment = "flex-end"
        bubble_color = "#DCF8C6"
        icon = "👤"
        direction = "row-reverse"
    else:
        alignment = "flex-start"
        bubble_color = "#F1F0F0"
        icon = "🤖"
        direction = "row"

    st.markdown(
        f"""
<div style="display: flex; justify-content: {alignment}; margin: 10px 0;">
    <div style="display: flex; flex-direction: {direction}; align-items: flex-start; max-width: 75%;">
        <div style="font-size: 22px; margin: 0 8px; line-height: 1.4;">
            {icon}
        </div>
        <div style="background-color: {bubble_color}; padding: 10px 14px; border-radius: 12px; color: black; word-wrap: break-word; overflow-wrap: break-word;">
            {message}
        </div>
    </div>
</div>
        """,
        unsafe_allow_html=True
    )

# Display previous messages
for role, message in st.session_state.history:
    show_message(role, message)


# Input
user_input = st.chat_input("Say something...")

if user_input:
    st.session_state.history.append(("user", user_input))

    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"message": user_input}
        )

        bot_reply = response.json()["reply"]

        st.session_state.history.append(("assistant", bot_reply))
        st.rerun()

    except Exception as e:
        st.error(f"Error: {e}")