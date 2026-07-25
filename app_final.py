import os
import streamlit as st

from ai import ask_ai
from internet import search_web
from voice import speak
from pdf_reader import read_pdf
from image_reader import analyze_image
from memory import load_memory, save_memory


# ===========================
# PAGE CONFIG
# ===========================

st.set_page_config(
    page_title="🤖 Vikash AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ===========================
# SESSION
# ===========================

if "messages" not in st.session_state:

    st.session_state.messages = load_memory()


if "internet_mode" not in st.session_state:

    st.session_state.internet_mode = False


if "voice_reply" not in st.session_state:

    st.session_state.voice_reply = False


if "pdf_text" not in st.session_state:

    st.session_state.pdf_text = ""


# ===========================
# TITLE
# ===========================

st.title("🤖 Vikash AI")

st.caption("Powered by Gemini 2.5 Flash")
# ===========================
# SIDEBAR
# ===========================

with st.sidebar:

    st.header("⚙️ Settings")

    st.session_state.internet_mode = st.toggle(
        "🌐 Internet Search",
        value=st.session_state.internet_mode
    )

    st.session_state.voice_reply = st.toggle(
        "🔊 Voice Reply",
        value=st.session_state.voice_reply
    )

    st.divider()

    uploaded_pdf = st.file_uploader(
        "📄 Upload PDF",
        type=["pdf"]
    )

    uploaded_image = st.file_uploader(
        "🖼️ Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    st.divider()

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        save_memory([])

        st.rerun()


# ===========================
# PDF
# ===========================

if uploaded_pdf:

    st.session_state.pdf_text = read_pdf(uploaded_pdf)

    st.success("✅ PDF Loaded")


# ===========================
# IMAGE
# ===========================

if uploaded_image:

    if st.button("🔍 Analyze Image"):

        with st.spinner("🤖 Analyzing Image..."):

            result = analyze_image(uploaded_image)

            st.write(result)


# ===========================
# CHAT HISTORY
# ===========================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ===========================
# CHAT INPUT
# ===========================

user_input = st.chat_input("💬 Ask me anything...")

if user_input:

    # -----------------------
    # USER MESSAGE
    # -----------------------
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # -----------------------
    # PROMPT
    # -----------------------
    prompt = user_input

    # PDF Context
    if st.session_state.pdf_text.strip():

        prompt = f"""
Answer using the PDF content.

PDF:
{st.session_state.pdf_text}

Question:
{user_input}
"""

    # Internet Context
    if st.session_state.internet_mode:

        with st.spinner("🌐 Searching Web..."):

            web_data = search_web(user_input)

            prompt += f"""

Latest Web Information:

{web_data}
"""

    # -----------------------
    # AI RESPONSE
    # -----------------------
    with st.chat_message("assistant"):

        with st.spinner("🤖 Vikash AI is thinking..."):

            ai_reply = ask_ai(prompt)

            st.markdown(ai_reply)

            # Voice Reply
            if st.session_state.voice_reply:

                audio_path = speak(ai_reply)

                if audio_path:

                    st.audio(audio_path, format="audio/mp3")

                    try:
                        os.remove(audio_path)
                    except:
                        pass

    # -----------------------
    # SAVE RESPONSE
    # -----------------------
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_reply
        }
    )

    save_memory(st.session_state.messages)

    st.rerun()

# ===========================
# DOWNLOAD CHAT
# ===========================

st.divider()

chat_text = ""

for msg in st.session_state.messages:

    chat_text += f"{msg['role'].upper()}:\n{msg['content']}\n\n"

st.download_button(
    label="📥 Download Chat",
    data=chat_text,
    file_name="vikash_ai_chat.txt",
    mime="text/plain",
    use_container_width=True
)


# ===========================
# CHAT INFO
# ===========================

st.sidebar.divider()

st.sidebar.info(
    f"💬 Total Messages : {len(st.session_state.messages)}"
)

st.sidebar.success("✅ Vikash AI Final v1.0")