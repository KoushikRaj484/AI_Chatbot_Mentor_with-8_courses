import streamlit as st
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
    AIMessagePromptTemplate,
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Python Mentoring Page")
st.title("🐍 Welcome to Python Developer Mentoring Session")

# ---------------- ENV ----------------
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("gemini")

# ---------------- VALIDATE SESSION ----------------
exp = st.session_state.get("exp")

# ---------------- SESSION STATE ----------------
if "chat_ui" not in st.session_state:
    st.session_state.chat_ui = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------- SYSTEM PROMPT ----------------
system_prompt = SystemMessagePromptTemplate.from_template(
    """
You are an expert Python Developer mentor with {exp} years of experience.
You only answer Python-related questions.
If asked anything outside Python, politely refuse. dont provide answers to non python questions.
Keep answers concise (max 3 sentences).
"""
)

# ---------------- DISPLAY CHAT ----------------
for msg in st.session_state.chat_ui:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------------- CHAT INPUT ----------------
user_input = st.chat_input("Ask your Python question here:")

if user_input:

    # ---- END CHAT ----
    if user_input.lower().strip() == "bye":
        chat_text = ""
        for msg in st.session_state.chat_ui:
            chat_text += f"{msg['role'].upper()}: {msg['content']}\n\n"

        st.success("Chat ended 👋 Download your conversation below")

        st.download_button(
            "📥 Download Chat",
            chat_text,
            file_name="python_mentor_chat.txt",
            mime="text/plain"
        )
        st.stop()

    # ---- USER MESSAGE ----
    st.chat_message("user").write(user_input)
    st.session_state.chat_ui.append({"role": "user", "content": user_input})

    human_prompt = HumanMessagePromptTemplate.from_template("{question}")
    st.session_state.chat_history.append(
        human_prompt.format(question=user_input)
    )

    # ---------------- PROMPT BUILD ----------------
    prompt = ChatPromptTemplate.from_messages(
        [system_prompt] + st.session_state.chat_history
    )

    formatted_messages = prompt.format_messages(exp=exp)

    # ---------------- LLM ----------------
    model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.4
    )

    response = model.invoke(formatted_messages)

    # ---- ASSISTANT MESSAGE ----
    st.chat_message("assistant").write(response.content)
    st.session_state.chat_ui.append(
        {"role": "assistant", "content": response.content}
    )

    ai_prompt = AIMessagePromptTemplate.from_template("{answer}")
    st.session_state.chat_history.append(
        ai_prompt.format(answer=response.content)
    )
