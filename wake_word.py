import sounddevice as sd
import queue
import vosk
import sys
import json

q = queue.Queue()
model = vosk.Model("vosk-model")
recognizer = vosk.KaldiRecognizer(model, 16000)

def callback(indata, frames, time, status):
    if status:
        print(status, file=sys.stderr)
    # 👇 Correct for RawInputStream
    if recognizer.AcceptWaveform(bytes(indata)):
        result = json.loads(recognizer.Result())
        if "jarvis" in result.get("text", "").lower():
            q.put("wake")

def listen_for_wake_word():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        print("Listening for wake word...")
        while True:
            if not q.empty():
                break
