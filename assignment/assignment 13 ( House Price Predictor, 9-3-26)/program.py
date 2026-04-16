import numpy as np
from sklearn.linear_model import LinearRegression

# Dataset (Area vs Price)
X = np.array([500, 700, 900, 1100, 1300]).reshape(-1, 1)
Y = np.array([150000, 200000, 250000, 300000, 350000])

# Create model
model = LinearRegression()

# Train model
model.fit(X, Y)

# Predict prices for training data
predicted_prices = model.predict(X)

print("Predicted Prices for given areas:")
for i in range(len(X)):
    print(f"Area: {X[i][0]} sq.ft -> Price: {predicted_prices[i]:.2f}")

# Test with new input
new_area = 1000
predicted_price = model.predict([[new_area]])

print(f"\nPredicted Price for {new_area} sq.ft: ₹{predicted_price[0]:.2f}")