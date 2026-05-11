import os
import uuid
import speech_recognition as sr

def recognize_speech(save_to_file=False):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    file_path = None
    if save_to_file:
        # Save into audio/ folder with unique name
        base_dir = os.path.dirname(os.path.dirname(__file__))  # project root
        audio_dir = os.path.join(base_dir, "audio")
        os.makedirs(audio_dir, exist_ok=True)

        file_path = os.path.join(audio_dir, f"input_{uuid.uuid4().hex}.wav")
        with open(file_path, "wb") as f:
            f.write(audio.get_wav_data())

   # Duration in seconds, rounded to 2 decimal places
    duration_seconds = round(len(audio.frame_data) / audio.sample_rate, 2)

    try:
        sentence = r.recognize_google(audio)
        # Return sentence, file path, and duration
        return sentence, file_path, duration_seconds
    except sr.UnknownValueError:
        return None, file_path, duration_seconds
