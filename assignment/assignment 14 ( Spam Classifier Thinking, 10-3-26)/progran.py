import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

# ---------------------------
# Load Dataset (CSV)
# ---------------------------
df = pd.read_csv("spam_dataset_sample.csv")

print("Dataset Preview:\n")
print(df.head())

# ---------------------------
# Features & Labels
# ---------------------------
X = df["message"]
y = df["label"]

# ---------------------------
# Text Vectorization
# ---------------------------
vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# ---------------------------
# Train-Test Split
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized, y, test_size=0.3, random_state=42
)

# ---------------------------
# Train Model
# ---------------------------
model = MultinomialNB()
model.fit(X_train, y_train)

# ---------------------------
# Predictions
# ---------------------------
y_pred = model.predict(X_test)

# ---------------------------
# Evaluation
# ---------------------------
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred, labels=["spam", "ham"])

print(f"\nAccuracy: {accuracy:.2f}")
print("\nConfusion Matrix:\n", cm)

# ---------------------------
# Test with New Input
# ---------------------------
new_msg = ["You have won a free lottery!"]
new_vec = vectorizer.transform(new_msg)
prediction = model.predict(new_vec)

print("\nNew Message:", new_msg[0])
print("Prediction:", prediction[0])