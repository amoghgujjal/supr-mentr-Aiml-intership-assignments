import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

# Download required resources (run once)
nltk.download('punkt')
nltk.download('stopwords')

# Sample sentences
sentences = [
    "OMG!!! This movie is AMAZING 😍!!!",
    "I can't believe this happened...",
    "Heyyy!!! How are youuuu???",
    "This is a simple test sentence."
]

# Load stopwords
stop_words = set(stopwords.words('english'))

def preprocess(text):
    # 1. Lowercase
    text = text.lower()
    
    # 2. Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    # 3. Tokenization
    words = word_tokenize(text)
    
    # 4. Remove stopwords
    filtered_words = [word for word in words if word not in stop_words]
    
    # 5. Join words
    return " ".join(filtered_words)

# Test preprocessing
for i, sentence in enumerate(sentences, 1):
    cleaned = preprocess(sentence)
    print(f"Original {i}: {sentence}")
    print(f"Cleaned  {i}: {cleaned}")
    print("-" * 50)