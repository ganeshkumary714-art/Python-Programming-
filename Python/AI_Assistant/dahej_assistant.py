import pyttsx3
import pywhatkit
import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer

# ---------------- Voice setup ----------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Dahej:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- Vosk setup ----------------
# Change path below to your extracted model folder
model_path = r"C:\Users\Ganesh\Downloads\vosk-model-small-en-us-0.15"
model = Model(model_path)
recognizer = KaldiRecognizer(model, 16000)

audio_q = queue.Queue()

def callback(indata, frames, time, status):
    if status:
        print(status)
    audio_q.put(bytes(indata))

# ---------------- Main Loop ----------------
def run_dahej():
    speak("Namaste Ganesh! Main Dahej assistant ready hoon. Aap kuch bol sakte hain.")
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=callback):
        while True:
            data = audio_q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                query = result.get("text", "").lower()

                if query:
                    print("Aap:", query)

                    if "play" in query or "song" in query:
                        song = query.replace("play", "").replace("song", "").strip()
                        speak(f"YouTube par {song} chala raha hoon.")
                        pywhatkit.playonyt(song)

                    elif "search" in query or "find" in query:
                        search_query = query.replace("search", "").replace("find", "").strip()
                        speak(f"{search_query} ke results la raha hoon.")
                        pywhatkit.search(search_query)

                    elif "exit" in query or "stop" in query or "band" in query:
                        speak("Thik hai Ganesh, main band ho raha hoon. Alvida!")
                        break

                    else:
                        speak("Maaf kijiye, main samajh nahi paya. Dobara boliye.")
            # loop continues to listen

if __name__ == "_main_":
    run_dahej()