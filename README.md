
# 🤖 MyJarvis — Voice-Controlled AI Assistant

**MyJarvis** is an intelligent voice assistant built with Python, Vosk, and Streamlit. It recognizes custom wake words, responds to voice commands, sends emails, fetches weather updates, sets reminders, plays music, opens websites, and much more—all with a sleek UI.

---

## 📂 Project Structure

```
MyJarvis/
├── app.py                  # Streamlit UI and main control loop
├── custom_commands.py      # Command execution logic
├── wake_word.py            # Wake word listener using Vosk & sounddevice
├── requirements.txt        # Python dependencies
├── vosk-model/             # Vosk ASR model (download separately)
├── venv/                   # Python virtual environment (optional)
```

---

## ⚙️ Features

- 🎤 **Wake Word Activation** ("Jarvis")
- 🔊 **Text-to-Speech (TTS)** responses
- 📩 **Send Emails** with SMTP (Gmail compatible)
- 🎵 **Play Random Local Music**
- ⏰ **Set Reminders** with timers
- 🌤️ **Weather Updates** (via OpenWeatherMap)
- 🌐 **Open websites** (YouTube, Google, etc.)
- 📝 **Open Notepad** and other apps
- 📋 **Custom Commands** dispatcher
- 🧠 Built with `vosk`, `pyttsx3`, `sounddevice`, `streamlit`, `speechrecognition`

---

## 🧠 Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/MyJarvis.git
cd MyJarvis
```

### 2. (Optional) Create and Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # On Windows
```

### 3. Install Dependencies

> 💡 Fix `smtplib` warning: It's part of Python's standard library, so **remove it from `requirements.txt`** if pip fails.

```bash
pip install -r requirements.txt
```

### 4. Download and Setup Vosk Model

Download from: https://alphacephei.com/vosk/models

Unzip into:

```
MyJarvis/vosk-model/
```

Make sure it contains `model.conf`, `am`, `graph`, etc.

---

## 🚀 Running the App

```bash
streamlit run app.py
```

This will launch the web interface. Say "Jarvis" to activate the assistant or enter a manual command.

---

## 💬 Example Voice Commands

| Command Type        | Example                                       |
|---------------------|-----------------------------------------------|
| Open Website        | "Open YouTube", "Open Google"                |
| System Control      | "Shutdown", "Restart", "Open Notepad"        |
| Play Music          | "Play music"                                 |
| Reminder            | "Remind me to take medicine in 2 minutes"    |
| Email               | "Send email to test@example.com about hello" |
| Weather             | "What's the weather in Delhi?"               |

---

## 🛠️ Customization

- **Add new commands** → Edit `custom_commands.py`
- **Change wake word** → Modify `wake_word.py`
- **Change music folder** → Update path in `custom_commands.py`

---

## 🧪 Troubleshooting

### `RuntimeError: run loop already started`
This occurs with `pyttsx3` in Streamlit. Solution: Use `threading.Thread(target=engine.runAndWait).start()` instead of `engine.runAndWait()` directly.

### `ModuleNotFoundError`
Ensure all modules from `requirements.txt` are installed. For `PyAudio`, use pre-built wheels if needed.

### Weather returns `None`?
Add debugging:
```python
print(f"Extracted city: {city}")
```
and verify your [OpenWeatherMap API Key](https://openweathermap.org/api) is working.

---

## ☁️ Deployment Notes

### For Web Use (Streamlit Cloud):
- Exclude `venv/`
- Upload `vosk-model` folder (or use a lightweight model)
- Remove PyAudio (unsupported on cloud)

---

## 📧 Email Setup

> Gmail users must enable "App Passwords" for third-party SMTP.

```python
sender_email = "youremail@gmail.com"
sender_password = "your_app_password"
```

Avoid hardcoding. Use environment variables or `st.secrets`.

---

## 🔒 Security Note

- Never commit real passwords or API keys.
- Use `.env` or `st.secrets` for production.

---

## 📄 License

This project is MIT-licensed. Feel free to fork, extend, and contribute.
