import speech_recognition as sr
from googletrans import Translator
from gtts import gTTS
import os

print("=== AI Speech Translation System ===")

# -------- SPEECH TO TEXT --------
recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("🎤 Speak now...")
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

try:
    spoken_text = recognizer.recognize_google(audio)
    print("You said:", spoken_text)

except sr.UnknownValueError:
    print("Sorry, could not understand audio")
    exit()

except sr.RequestError:
    print("Speech service error")
    exit()

# -------- TRANSLATION --------
translator = Translator()

target_language = input("Enter target language code (hi / kn / ta / te / en): ")

translated = translator.translate(spoken_text, dest=target_language)
translated_text = translated.text

print("Translated text:", translated_text)

# -------- TEXT TO SPEECH --------
tts = gTTS(text=translated_text, lang=target_language)
tts.save("output.mp3")

print("🔊 Playing translated speech...")
os.system("start output.mp3")




