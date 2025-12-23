import streamlit as st
import os
from dotenv import load_dotenv

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import (
    ChatPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
    AIMessagePromptTemplate,
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Agentic AI Mentoring Page")
st.title("📊 Welcome to Agentic AI Mentoring Session")

# ---------------- ENV ----------------
load_dotenv()

HF_TOKEN = os.getenv("hugg")
if not HF_TOKEN:
    st.error("HuggingFace token not found in .env file")
    st.stop()

# ---------------- SESSION VALIDATION ----------------
if "exp" not in st.session_state:
    st.warning("Please start from the main page and select experience.")
    st.stop()

exp = str(st.session_state.get("exp", "0"))

# ---------------- LOAD MODEL (STABLE HF MODEL) ----------------
h = HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    huggingfacehub_api_token=HF_TOKEN,
    max_new_tokens=256,
    temperature=0.3,
    do_sample=True,
    streaming=False,
    return_full_text=False
)

model = ChatHuggingFace(llm=h)

# ---------------- SESSION STATE ----------------
if "chat_ui" not in st.session_state:
    st.session_state.chat_ui = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------- SYSTEM PROMPT ----------------
system_prompt = SystemMessagePromptTemplate.from_template(
    """
You are an expert Agentic AI mentor with {exp} years of experience.
You only answer Agentic AI-related questions.
If asked anything outside Agentic AI, politely refuse.
Keep answers concise (max 3 sentences).
"""
)

# ---------------- DISPLAY CHAT ----------------
for msg in st.session_state.chat_ui:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------------- CHAT INPUT ----------------
user_input = st.chat_input("Ask your Agentic AI question here...")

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
            file_name="AgenticAI_mentor_chat.txt",
            mime="text/plain"
        )
        st.stop()

    # ---- USER MESSAGE ----
    st.chat_message("user").write(user_input)
    st.session_state.chat_ui.append(
        {"role": "user", "content": user_input}
    )

    human_prompt = HumanMessagePromptTemplate.from_template("{question}")
    st.session_state.chat_history.append(
        human_prompt.format(question=user_input)
    )

    # -------- LIMIT CHAT HISTORY (IMPORTANT) --------
    MAX_MESSAGES = 6
    st.session_state.chat_history = st.session_state.chat_history[-MAX_MESSAGES:]

    # ---------------- PROMPT BUILD ----------------
    prompt = ChatPromptTemplate.from_messages(
        [system_prompt] + st.session_state.chat_history
    )

    formatted_messages = prompt.format_messages(exp=exp)

    if not formatted_messages:
        st.error("Prompt is empty. Please try again.")
        st.stop()

    # ---------------- LLM CALL (SAFE) ----------------
    try:
        response = model.invoke(formatted_messages)
    except Exception as e:
        st.error(f"LLM Error: {e}")
        st.stop()

    # ---- ASSISTANT MESSAGE ----
    st.chat_message("assistant").write(response.content)
    st.session_state.chat_ui.append(
        {"role": "assistant", "content": response.content}
    )

    ai_prompt = AIMessagePromptTemplate.from_template("{answer}")
    st.session_state.chat_history.append(
        ai_prompt.format(answer=response.content)
    )
