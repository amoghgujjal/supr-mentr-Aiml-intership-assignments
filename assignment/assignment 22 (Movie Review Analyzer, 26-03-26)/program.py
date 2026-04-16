from textblob import TextBlob

# Function to classify sentiment
def get_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0:
        return "Positive 😊"
    elif polarity < 0:
        return "Negative 😡"
    else:
        return "Neutral 😐"

# Sample reviews
reviews = [
    "This product is amazing, I love it!",
    "Worst experience ever, very disappointed.",
    "It is okay, not great but not bad.",
    "Absolutely fantastic service and quality!",
    "The item is bad and broke quickly."
]

# Test the model
for i, review in enumerate(reviews, 1):
    sentiment = get_sentiment(review)
    print(f"Review {i}: {review}")
    print(f"Sentiment: {sentiment}")
    print("-" * 50)