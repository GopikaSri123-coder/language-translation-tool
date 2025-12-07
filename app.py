from googletrans import Translator

# Create translator object
translator = Translator()

print("====== LANGUAGE TRANSLATION TOOL ======")

# Get input from user
text = input("Enter text to translate: ")
source = input("From language (en / ta / hi): ")
target = input("To language (en / ta / hi): ")

# Translate
translated = translator.translate(text, src=source, dest=target)

# Display output
print("\n✅ Translated Text:")
print(translated.text)
