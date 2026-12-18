# Question 11 - Linear Regression (Diabetes dataset)

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load the Diabetes dataset
data = load_diabetes()

# Use only one feature (column 2 = BMI) so it is simple linear regression
# reshape(-1, 1) converts it into a 2D array as sklearn expects
X = data.data[:, 2].reshape(-1, 1)
y = data.target                      # disease progression score

# 80% train / 20% test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create and train the linear regression model (fits y = m*x + c)
model = LinearRegression()
model.fit(X_train, y_train)

# Predict values for the test set
y_pred = model.predict(X_test)

print("Predicted Scores:", y_pred)

# MSE: average squared error (lower is better)
print("MSE:", mean_squared_error(y_test, y_pred))

# R2 score: how much variance the model explains (closer to 1 is better)
print("R2 Score:", r2_score(y_test, y_pred))
