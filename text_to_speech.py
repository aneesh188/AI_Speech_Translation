from gtts import gTTS
import os

print("=== TEXT TO SPEECH TEST ===")

# Take text input
text = input("Enter text to convert to speech: ")

# Language code
language = input("Enter language code (en / hi / kn / ta): ")

# Convert text to speech
tts = gTTS(text=text, lang=language)

# Save audio file
filename = "output.mp3"
tts.save(filename)

print("Audio saved as", filename)

# Play audio (Windows)
os.system("start output.mp3")