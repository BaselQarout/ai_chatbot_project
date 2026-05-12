import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("AI Chatbot")

if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = None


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


def create_chat():
    response = requests.post(f"{API_URL}/chats")
    response.raise_for_status()
    return response.json()["chat_id"]


def load_chats():
    response = requests.get(f"{API_URL}/chats")
    response.raise_for_status()
    return response.json()["chats"]


def load_messages(chat_id: int):
    response = requests.get(f"{API_URL}/chats/{chat_id}/messages")
    response.raise_for_status()
    return response.json()["messages"]


with st.sidebar:
    st.header("Chats")

    if st.button("➕ New Chat"):
        st.session_state.active_chat_id = create_chat()
        st.rerun()

    try:
        chats = load_chats()

        for chat in chats:
            label = chat["title"]

            if st.button(label, key=f"chat-{chat['id']}"):
                st.session_state.active_chat_id = chat["id"]
                st.rerun()

    except Exception as e:
        st.error(f"Could not load chats: {e}")


if st.session_state.active_chat_id is None:
    st.info("Create or select a chat from the sidebar.")
    st.stop()


try:
    messages = load_messages(st.session_state.active_chat_id)

    for message in messages:
        show_message(message["role"], message["content"])

except Exception as e:
    st.error(f"Could not load messages: {e}")


user_input = st.chat_input("Say something...")

if user_input:
    try:
        response = requests.post(
            f"{API_URL}/chats/{st.session_state.active_chat_id}/messages",
            json={"message": user_input}
        )

        response.raise_for_status()
        st.rerun()

    except Exception as e:
        st.error(f"Error: {e}")