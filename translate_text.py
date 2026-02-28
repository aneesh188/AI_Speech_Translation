from googletrans import Translator

translator = Translator()

print("=== TEXT TRANSLATION TEST ===")

text = input("Enter text to translate: ")
target_language = input("Enter target language code (hi / kn / ta / te): ")

translated = translator.translate(text, dest=target_language)

print("Translated text:", translated.text)
