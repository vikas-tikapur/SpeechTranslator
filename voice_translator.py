import speech_recognition as sr   # Library for converting speech to text
from googletrans import Translator # Library for translating text between languages
import pyttsx3                     # Library for text-to-speech (TTS) conversion

# Initialize the required modules
recognizer = sr.Recognizer()   # Recognizer object to capture speech
translator = Translator()      # Translator object to perform translation
engine = pyttsx3.init()        # Initialize TTS engine

# Capture speech input from microphone
with sr.Microphone() as source:   # Use the default microphone as input source
    print("🎤 Say something in Hindi...") 
    audio = recognizer.listen(source)  # Listen to the audio until silence

try:
    # Step 1: Convert Hindi speech to text
    hindi_text = recognizer.recognize_google(audio, language="hi-IN")  
    print("You said (Hindi):", hindi_text)

    # Step 2: Translate the Hindi text into English
    translated = translator.translate(hindi_text, src="hi", dest="en")
    print("English Translation:", translated.text)

    # Step 3: Convert the translated English text to speech
    engine.say(translated.text)   # Pass the translated text to speech engine
    engine.runAndWait()           # Run the speech engine to speak out loud

# Handle any errors that occur (e.g., no speech detected, internet issue, etc.)
except Exception as e:
    print("Error:", str(e))
