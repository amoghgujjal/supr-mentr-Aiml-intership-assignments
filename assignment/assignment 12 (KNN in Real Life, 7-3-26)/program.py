import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# User-Movie Matrix
data = np.array([
    [5, 3, 0],  # U1
    [4, 0, 0],  # U2
    [1, 1, 0],  # U3
    [0, 5, 4]   # U4
])

# Compute similarity
similarity = cosine_similarity(data)

print("User Similarity Matrix:\n")
print(similarity)

# Find most similar to U1
u1_similar = similarity[0]
most_similar_user = np.argmax(u1_similar[1:]) + 1

print("\nMost similar user to U1 is: U", most_similar_user + 1)