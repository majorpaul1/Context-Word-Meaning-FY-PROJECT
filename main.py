# main.py (CLI version)

from modules.speech_recognition import recognize_speech
from modules.text_processing import tokenize_sentence
from modules.wsd import get_contextual_meanings
from modules.interface import playback_user_voice, speak_output

def main():
    print("CLI Speech Analyzer")
    print("Type 'record' to capture speech, or 'exit' to quit.")

    while True:
        command = input("\nCommand: ").strip().lower()

        if command == "exit":
            print("Goodbye!")
            break

        elif command == "record":
            # Case 1: Record audio and playback
            sentence, audio_file = recognize_speech(save_to_file=True)
            if not sentence:
                print("Could not understand audio.")
                continue

            print(f"Recognized sentence: {sentence}")
            words = tokenize_sentence(sentence)
            print(f"Tokenized words: {words}")

            # Playback the user's recorded voice
            playback_user_voice(audio_file)

            # Let user pick a word
            selected_word = input("Select a word for meaning: ").strip()
            if selected_word in words:
                meaning = get_contextual_meanings(sentence, selected_word)
                print(f"Meaning of '{selected_word}': {meaning}")

                # Speak the meaning output
                speak_output(meaning)
            else:
                print("Word not found in sentence.")

        else:
            print("Unknown command. Use 'record' or 'exit'.")

if __name__ == "__main__":
    main()
