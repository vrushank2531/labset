# Question 15 - Decision Tree using Entropy (ID3-style)
# Needs churn.csv in the same folder, with a 'churn' target column
# and numeric feature columns

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, confusion_matrix

# Read the dataset
data = pd.read_csv('churn.csv')

# X = all columns except 'churn', y = the 'churn' column (target)
X = data.drop(columns='churn')
y = data['churn']

# 80% train / 20% test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# criterion='entropy' makes the tree split on information gain, as in ID3
model = DecisionTreeClassifier(criterion='entropy', random_state=42)
model.fit(X_train, y_train)

# Entropy of the root node (the whole training data before any split)
print("Entropy:", model.tree_.impurity[0])

# Predict on the test set and evaluate
y_pred = model.predict(X_test)
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Accuracy:", accuracy_score(y_test, y_pred) * 100, "%")

# Importance of each feature (based on how much it reduces entropy)
print("Information Gain:", model.feature_importances_)

# Draw the decision tree
plt.figure(figsize=(20, 10))
plot_tree(model, feature_names=X.columns, class_names=['Stay', 'Churn'], filled=True)
plt.show()
