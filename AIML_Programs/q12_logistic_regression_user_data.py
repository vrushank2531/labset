# Question 12 - Logistic Regression (User_Data.csv)
# Needs User_Data.csv in the same folder, with columns:
# Age, EstimatedSalary, Purchased

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, accuracy_score

# Read the dataset from the CSV file
data = pd.read_csv("User_Data.csv")

# Features (inputs) and target (output: 1 = purchased, 0 = not purchased)
X = data[['Age', 'EstimatedSalary']]
y = data['Purchased']

# 75% train / 25% test split (no random_state, so the split changes every run)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25
)

# Create and train the logistic regression classifier
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict on the test set
y_pred = model.predict(X_test)

# Fraction of correct predictions
accuracy = accuracy_score(y_test, y_pred)

print("Predictions:", y_pred)
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Accuracy:", accuracy * 100, "%")
print("Error Rate:", (1 - accuracy) * 100, "%")   # error = 100% - accuracy
