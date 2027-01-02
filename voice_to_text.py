import speech_recognition as sr

recognizer = sr.Recognizer()

try:
    with sr.Microphone() as source:
        print("Adjusting background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=2)

        print("Speak something...")
        audio = recognizer.listen(source)

            hindi_text = None
        english_text = None

        try:
            hindi_text = recognizer.recognize_google(
                audio, language="hi-IN"
            )
        except sr.UnknownValueError:
            pass

        try:
            english_text = recognizer.recognize_google(
                audio, language="en-IN"
            )
        except sr.UnknownValueError:
            pass

        if hindi_text and any('\u0900' <= c <= '\u097F' for c in hindi_text):
            text = hindi_text
        elif english_text:
            text = english_text
        elif hindi_text:
            text = hindi_text
            hindi_text = None
    english_text = None

    try:
        hindi_text = recognizer.recognize_google(audio, language="hi-IN")
    except sr.UnknownValueError:
        pass

    try:
        english_text = recognizer.recognize_google(audio, language="en-IN")
    except sr.UnknownValueError:
        pass

    if hindi_text and any('\u0900' <= c <= '\u097F' for c in hindi_text):
        text = hindi_text
    elif english_text:
        text = english_text
    elif hindi_text:
        text = hindi_text
    else:
        raise sr.UnknownValueError()()(audio, language="hi-IN")

    print("Your Speech:", text)

    with open("output.txt", "a", encoding="utf-8") as file:
        file.write(text + "\n")

    print("Text saved successfully!")

except sr.UnknownValueError:
    print("Sorry, voice not understood.")

except sr.RequestError:
    print("Internet connection error.")

except Exception as e:
    print("Error:", e)
