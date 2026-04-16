from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

# Documents
docs = [
    "Machine learning is amazing and powerful",
    "Deep learning is a part of machine learning",
    "Python is widely used for machine learning",
    "Artificial intelligence and machine learning are related",
    "Data science uses machine learning techniques"
]

# TF-IDF Vectorization
vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = vectorizer.fit_transform(docs)

# Convert to DataFrame
df = pd.DataFrame(tfidf_matrix.toarray(), columns=vectorizer.get_feature_names_out())

# Extract top 3 keywords per document
top_keywords = {}

for i in range(len(docs)):
    top = df.iloc[i].sort_values(ascending=False).head(3)
    top_keywords[f'Document {i+1}'] = list(top.index)

# Display results
for doc, words in top_keywords.items():
    print(doc, ":", words)