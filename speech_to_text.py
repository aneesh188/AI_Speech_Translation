import speech_recognition as sr

# Create recognizer object
recognizer = sr.Recognizer()

# Use microphone as input sourc e
with sr.Microphone() as source:
    print("🎤 Speak something...")
    recognizer.adjust_for_ambient_noise(source)
    audio = recognizer.listen(source)

# Try converting speech to text
try:
    text = recognizer.recognize_google(audio)
    print("You said:", text)

except sr.UnknownValueError:
    print("Sorry, I could not understand the audio")

except sr.RequestError:
    print("Could not request results from Google Speech API")