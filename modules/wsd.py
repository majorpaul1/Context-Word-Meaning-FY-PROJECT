import torch
import numpy as np
from transformers import AutoTokenizer, AutoModel
from nltk.corpus import wordnet as wn
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk import pos_tag, word_tokenize

# --- POS filtering helpers ---
def get_wordnet_pos(treebank_tag):
    if treebank_tag.startswith('J'):
        return wn.ADJ
    elif treebank_tag.startswith('V'):
        return wn.VERB
    elif treebank_tag.startswith('N'):
        return wn.NOUN
    elif treebank_tag.startswith('R'):
        return wn.ADV
    else:
        return None

def filter_synsets_by_pos(sentence, target_word):
    tokens = word_tokenize(sentence)
    tagged = pos_tag(tokens)
    for word, tag in tagged:
        if word.lower() == target_word.lower():
            wn_pos = get_wordnet_pos(tag)
            if wn_pos:
                return wn.synsets(target_word, pos=wn_pos)
    return wn.synsets(target_word)  # fallback if no POS match

# --- Embedding setup ---
tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
model = AutoModel.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")

def get_embedding(text):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=128)
    with torch.no_grad():
        outputs = model(**inputs)
    return outputs.last_hidden_state.mean(dim=1).detach().numpy()

# --- Main contextual meaning function ---
def get_contextual_meanings(sentence, target_word, top_n=3):
    sentence_emb = get_embedding(sentence)

    # Use POS filtering here
    synsets = filter_synsets_by_pos(sentence, target_word)
    if not synsets:
        return "N/A", [{
            "definition": f"No WordNet senses found for '{target_word}'",
            "examples": [],
            "accuracy": "0.00%"
        }]

    scored_senses = []
    for sense in synsets:
        gloss_text = sense.definition()
        if sense.examples():
            gloss_text += " " + " ".join(sense.examples())
        gloss_emb = get_embedding(gloss_text)
        score = cosine_similarity(sentence_emb, gloss_emb)[0][0]
        scored_senses.append((score, sense))

    scored_senses.sort(key=lambda x: x[0], reverse=True)

    results = []
    for score, sense in scored_senses[:top_n]:
        accuracy = f"{float(score * 100):.2f}%"  # convert to percentage string
        results.append({
            "definition": sense.definition(),
            "examples": sense.examples(),
            "accuracy": accuracy
        })

    return scored_senses[0][1].pos(), results
def batch_disambiguate(sentence, top_n=3):
    """
    Disambiguate all ambiguous words in a sentence.
    Returns a dictionary: {word: [meanings]}.
    """
    tokens = word_tokenize(sentence)
    results = {}

    for token in tokens:
        synsets = wn.synsets(token)
        if len(synsets) > 1:  # only bother with ambiguous words
            pos, meanings = get_contextual_meanings(sentence, token, top_n=top_n)
            formatted_meanings = []
            for entry in meanings:
                formatted_meanings.append({
                    "definition": entry["definition"],
                    "examples": entry["examples"],
                    "accuracy": entry["accuracy"]
                })
            results[token] = formatted_meanings

    return results
