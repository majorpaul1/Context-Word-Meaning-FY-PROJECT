from flask import Flask, render_template, request, jsonify
from modules.speech_recognition import recognize_speech
from modules.text_processing import tokenize_sentence
from modules.wsd import get_contextual_meanings, batch_disambiguate
from modules.interface import playback_user_voice, speak_output
from nltk.corpus import wordnet as wn

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")   # navigation hub

@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    if request.method == "POST":
        sentence = request.form["sentence"]
        word = request.form.get("word")
        action = request.form["action"]

        if action == "wsd":
            # Guard clause: check for empty inputs
            if not sentence or not word:
                return render_template(
                    "wsd.html",
                    sentence=sentence,
                    word=word,
                    pos="N/A",
                    meanings=[{
                        "definition": "Please enter both a sentence and a target word.",
                        "examples": [],
                        "accuracy": "0.00%"
                    }]
                )

            # Normal case: run disambiguation
            pos, meanings = get_contextual_meanings(sentence, word)
            return render_template(
                "wsd.html",
                sentence=sentence,
                word=word,
                pos=pos,
                meanings=meanings
            )

        elif action == "compare":
            if not word:
                return render_template(
                    "compare.html",
                    sentence=sentence,
                    word=word,
                    contextual=["No word provided"],
                    dictionary=[]
                )

            # Contextual meanings (sentence-based scoring)
            pos, contextual = get_contextual_meanings(sentence, word)

            # Dictionary meanings (raw WordNet definitions)
            dictionary = []
            for s in wn.synsets(word):
                dictionary.append({
                    "definition": s.definition(),
                    "examples": s.examples(),
                })

            return render_template(
                "compare.html",
                word=word,
                sentence=sentence,
                pos=pos,
                contextual=contextual,
                dictionary=dictionary
            )

        elif action == "batch":
            results = batch_disambiguate(sentence)
            return render_template(
                "batch.html",
                sentence=sentence,
                results=results
            )

    # GET request → show analyze page form
    return render_template("index.html")


@app.route("/process", methods=["POST"])
def process():
    data = request.get_json()

    # Case 1: No word selected yet → record audio
    if not data or "word" not in data:
        sentence, audio_file, duration = recognize_speech(save_to_file=True)
        if not sentence:
            return jsonify({"error": "Could not understand audio"})

        # Play back the user's recorded voice (server-side)
        playback_user_voice(audio_file)

        words = tokenize_sentence(sentence)
        return jsonify({
            "sentence": sentence,
            "words": words,
            "duration": duration
        })

    # Case 2: Word selected → get meaning
    else:
        sentence = data.get("sentence")
        selected_word = data["word"]
        duration = data.get("duration")  # carry duration forward

        pos, details = get_contextual_meanings(sentence, selected_word)

        # Speak the output aloud (server-side)
        speak_output(details[0]["definition"])

        return jsonify({
            "sentence": sentence,              # <-- added back
            "word": selected_word,
            "pos_tag": pos,
            "definition": details[0]["definition"],
            "examples": details[0]["examples"],
            "duration": duration
        })


if __name__ == "__main__":
    app.run(debug=True)

