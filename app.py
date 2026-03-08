import streamlit as st
from chatbot import get_response
import pandas as pd
import os

st.set_page_config(page_title="Customer Support Chatbot", layout="wide")

st.title("🤖 Multi-Language Customer Support Chatbot")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# -------- Sidebar --------
with st.sidebar:

    st.header("Support Bot")
    st.write("Ask questions in any language.")

    # Clear Chat
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    # Prepare chat text for download
    chat_text = ""
    for msg in st.session_state.messages:
        role = "User" if msg["role"] == "user" else "Bot"
        chat_text += f"{role}: {msg['content']}\n"

    # Download Chat
    st.download_button(
        label="Download Chat",
        data=chat_text,
        file_name="chat_conversation.txt",
        mime="text/plain"
    )

    st.write("Supported Languages:")
    st.write("English, Hindi, Telugu, Kannada, Tamil, Spanish, French")


# -------- Display Chat --------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# -------- User Input --------
user_input = st.chat_input("Ask your question")

if user_input:

    # Store user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    # Get chatbot response
    response = get_response(user_input)

    # Store bot response
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)

        # Feedback buttons
        col1, col2 = st.columns(2)

        if col1.button("👍 Helpful"):
            save_feedback(user_input, response, "Helpful")

        if col2.button("👎 Not Helpful"):
            save_feedback(user_input, response, "Not Helpful")


# -------- Feedback Function --------
def save_feedback(question, answer, feedback):

    file = "feedback.csv"

    data = {
        "question": [question],
        "answer": [answer],
        "feedback": [feedback]
    }

    df = pd.DataFrame(data)

    if os.path.exists(file):
        df.to_csv(file, mode="a", header=False, index=False)
    else:
        df.to_csv(file, index=False)

    st.success("Thank you for your feedback!")