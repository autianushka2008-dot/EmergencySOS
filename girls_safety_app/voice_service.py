try:
    import importlib
    pyttsx3 = importlib.import_module("pyttsx3")
except ImportError:
    pyttsx3 = None


def speak_alert():
    if pyttsx3 is None:
        print("Emergency alert activated. Sending help request.")
        return
    engine = pyttsx3.init()
    engine.say("Emergency alert activated. Sending help request.")
    engine.runAndWait()