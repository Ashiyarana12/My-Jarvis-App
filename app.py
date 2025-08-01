import streamlit as st
import pyttsx3
import speech_recognition as sr
from custom_commands import run_custom_command
from wake_word import listen_for_wake_word
import threading

def speak(text):
    def _speak():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=_speak).start()


# Init TTS
engine = pyttsx3.init()

# ---------------------------
# 🎨 UI CONFIG
# ---------------------------
st.set_page_config(
    page_title="MyJarvis",
    page_icon="🎙️",
    layout="centered",
)

st.markdown(
    """
    <style>
    body {
        background-color: #f5f5f5;
    }
    .big-title {
        font-size: 48px;
        font-weight: bold;
        color: #4CAF50;
    }
    .subtitle {
        font-size: 20px;
        color: #555;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------
# 🎙️ HEADER
# ---------------------------
st.image("Chatbot Chat Message.jpg", width=120)
st.markdown("<p class='big-title'>MyJarvis 🤖</p>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Your Personal Voice Assistant — Say **'Jarvis'** to wake me up!</p>", unsafe_allow_html=True)

# ---------------------------
# 📌 STATUS PLACEHOLDERS
# ---------------------------
wake_word_status = st.empty()
recognized_text = st.empty()
task_status = st.empty()

# ---------------------------
# 🎙️ BUTTONS + INPUT
# ---------------------------
col1, col2 = st.columns(2)

with col1:
    if st.button("🎧 Start Listening"):
        wake_word_status.info("Listening for wake word...")

        listen_for_wake_word()

        wake_word_status.success("✅ Wake word detected! Listening for your command...")

        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            st.info("Listening for your voice command...")
            audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio)
            recognized_text.success(f"**You said:** {command}")

            result = run_custom_command(command)
            task_status.success(f"✅ {result}")

            engine.say(result)
            engine.runAndWait()

        except sr.UnknownValueError:
            recognized_text.error("Sorry, I did not understand that.")
        except sr.RequestError:
            recognized_text.error("Speech Recognition service failed.")

with col2:
    manual_command = st.text_input("💬 Or type your command here:")
    if st.button("🚀 Run Command"):
        if manual_command:
            recognized_text.success(f"**Manual:** {manual_command}")
            result = run_custom_command(manual_command)
            task_status.success(f"✅ {result}")
            engine.say(result)
            engine.runAndWait()
        else:
            st.warning("Please enter a command to run.")

# ---------------------------
# 📢 FOOTER
# ---------------------------
st.markdown("---")
st.markdown(
    "<center><small>✨ Built with ❤️ using Streamlit — MyJarvis 2025</small></center>",
    unsafe_allow_html=True
)
   