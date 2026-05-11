import nltk
nltk.download("punkt")

def tokenize_sentence(sentence):
    return nltk.word_tokenize(sentence)