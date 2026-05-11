from modules.speech_recognition import recognize_speech
from modules.interface import playback_user_voice

import speech_recognition as sr
from playsound import playsound
import os
import uuid

def recognize_speech(save_to_file=False):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Speak now...")
        audio = r.listen(source, timeout=5, phrase_time_limit=5)

    file_path = None
    if save_to_file:
        audio_dir = "audio"
        os.makedirs(audio_dir, exist_ok=True)
        file_path = os.path.join(audio_dir, f"input_{uuid.uuid4().hex}.wav")
        with open(file_path, "wb") as f:
            f.write(audio.get_wav_data())

    duration = round(len(audio.frame_data) / audio.sample_rate, 2)

    try:
        sentence = r.recognize_google(audio)
        return sentence, file_path, duration
    except sr.UnknownValueError:
        return None, file_path, duration

def playback_user_voice(file_path):
    if file_path and os.path.exists(file_path):
        print("🔊 Playing back your voice...")
        playsound(file_path)

def main():
    print("CLI Speech Analyzer")
    print("Type 'record' to capture speech, or 'exit' to quit.")

    while True:
        command = input("\nCommand: ").strip().lower()

        if command == "exit":
            print("Goodbye! 👋")
            break

        elif command == "record":
            sentence, audio_file, duration = recognize_speech(save_to_file=True)
            if not sentence:
                print("❌ Could not understand audio.")
                continue

            print(f"📝 Recognized sentence: {sentence}")
            print(f"⏱️ Duration: {duration} seconds")

            playback_user_voice(audio_file)

        else:
            print("Unknown command. Use 'record' or 'exit'.")

if __name__ == "__main__":
    main()
