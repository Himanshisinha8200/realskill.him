
import speech_recognition as sr

recognizer = sr.Recognizer()

try:
    with sr.Microphone() as source:
        print("Speak something...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        audio = recognizer.listen(source)

    text = recognizer.recognize_google(audio)
    print("Your Speech:", text)

except sr.UnknownValueError:
    print("Voice not understood")

except sr.RequestError:
    print("Internet error")

except OSError as e:
    print("Microphone error:", e)
