import os
from playsound import playsound
import pyttsx3

def playback_user_voice(file_path):
    if file_path and os.path.exists(file_path):
        playsound(file_path)
        # After playback, delete the file to avoid locks
        try:
            os.remove(file_path)
            print(f"{file_path} deleted.")
        except PermissionError:
            print(f"Could not delete {file_path}, still in use.")

def speak_output(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
