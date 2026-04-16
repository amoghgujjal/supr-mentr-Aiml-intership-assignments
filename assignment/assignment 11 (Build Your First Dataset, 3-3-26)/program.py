import numpy as np
from sklearn.linear_model import LinearRegression

# Dataset (Study Hours vs Marks)
X = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)
Y = np.array([35, 40, 50, 55, 65, 70, 75, 85])

# Create model
model = LinearRegression()

# Train model
model.fit(X, Y)

# Predict marks for 9 hours of study
predicted_marks = model.predict([[9]])

print("Predicted Marks for 9 hours study:", predicted_marks[0])