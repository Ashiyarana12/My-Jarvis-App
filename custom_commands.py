import webbrowser
import os
import subprocess
import random
import datetime
import threading
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import pyttsx3
import requests

# ✅ Initialize TTS once globally
engine = pyttsx3.init()

# ✅ Speak safely in a separate thread
def speak(text):
    local_engine = pyttsx3.init()  # fresh instance
    local_engine.say(text)
    local_engine.runAndWait()
# ✅ Play random music
def play_random_music(music_folder):
    files = [f for f in os.listdir(music_folder) if f.endswith(('.mp3', '.wav'))]
    if files:
        music_file = random.choice(files)
        path = os.path.join(music_folder, music_file)
        os.startfile(path)
        speak(f"Playing {music_file}")
    else:
        speak("No music files found!")

# ✅ Set reminders
def set_reminder(reminder_text, delay_seconds):
    def remind():
        speak(f"Reminder: {reminder_text}")
    timer = threading.Timer(delay_seconds, remind)
    timer.start()
    speak(f"Reminder set for {delay_seconds // 60} minutes from now.")

# ✅ Send email
def send_email(recipient, subject, body):
    try:
        sender_email = "YOUR_EMAIL@gmail.com"
        sender_password = "YOUR_APP_PASSWORD"  # Use App Password for Gmail

        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, recipient, msg.as_string())
        server.quit()

        speak(f"Email sent to {recipient}!")
        return f"Email sent to {recipient}."
    except Exception as e:
        speak("Sorry, I couldn't send the email.")
        return f"Failed to send email: {e}"

# ✅ Get weather details (example using OpenWeatherMap)
def get_weather(city):
    api_key = "459913b374b06c1ae01627172084ca78"  # replace with your real API key
    base_url = "http://api.openweathermap.org/data/2.5/weather?"

    complete_url = f"{base_url}appid={api_key}&q={city}&units=metric"

    response = requests.get(complete_url)
    data = response.json()

    if data["cod"] != "404":
        main = data["main"]
        weather = data["weather"][0]
        temperature = main["temp"]
        description = weather["description"]
        weather_info = f"The weather in {city} is {description} with a temperature of {temperature}°C."
        speak(weather_info)
        return weather_info
    else:
        error_message = f"City {city} not found."
        speak(error_message)
        return error_message

# ✅ Main dispatcher
def run_custom_command(command):
    command = command.lower()

    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
        return "Opening YouTube..."

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")
        return "Opening Google..."

    elif "play music" in command:
        music_folder = "C:\\Users\\ashiy\\Music"  # Update path
        play_random_music(music_folder)
        return "Playing music..."

    elif "shutdown" in command:
        speak("Shutting down the system.")
        os.system("shutdown /s /t 1")
        return "Shutting down..."

    elif "restart" in command:
        speak("Restarting the system.")
        os.system("shutdown /r /t 1")
        return "Restarting..."

    elif "open notepad" in command:
        subprocess.Popen(["notepad.exe"])
        speak("Opening Notepad.")
        return "Opening Notepad..."

    elif "remind me" in command:
        try:
            parts = command.split("in")
            reminder_text = parts[0].replace("remind me to", "").strip()
            time_part = parts[1].strip()
            minutes = int(time_part.split()[0])
            set_reminder(reminder_text, minutes * 60)
            return f"Reminder set: {reminder_text} in {minutes} minute(s)."
        except Exception as e:
            return f"Could not set reminder: {e}"

    elif "send email" in command:
        try:
            parts = command.replace("send email to ", "").split(" about ")
            recipient = parts[0].strip()
            subject = "Jarvis Email"
            body = parts[1].strip()
            return send_email(recipient, subject, body)
        except Exception as e:
            return f"Could not parse email command: {e}"
    elif "weather" in command and "in" in command:
        try:
            city = command.split("in")[-1].strip()
            print(f"Extracted city: {city}")  # ✅ <-- Debug print goes here!
            return get_weather(city)
        except Exception as e:
            return f"Could not get weather: {e}"
    else:
        speak("Sorry, I don't know how to do that yet!")
        return "Sorry, I don't know how to do that yet!"
