import nltk

def setup_nltk_resources():
    print("Downloading required NLTK resources...")
    nltk.download('punkt')
    nltk.download('punkt_tab')
    nltk.download('wordnet')
    nltk.download('omw-1.4')
    nltk.download('averaged_perceptron_tagger_eng')

    print("All resources downloaded successfully!")

if __name__ == "__main__":
    setup_nltk_resources()
