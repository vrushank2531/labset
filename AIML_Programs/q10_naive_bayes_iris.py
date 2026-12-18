# Question 10 - Naive Bayes Classification (Iris dataset)

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import confusion_matrix, accuracy_score, classification_report

# Load the Iris dataset: X = features, y = class labels (0, 1, 2)
iris = load_iris()
X = iris.data
y = iris.target

# Split data: 80% training, 20% testing (random_state makes the split repeatable)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Gaussian Naive Bayes assumes each feature follows a normal distribution per class
model = GaussianNB()
model.fit(X_train, y_train)          # train the model

# Predict the classes of the test set
y_pred = model.predict(X_test)

# Confusion matrix: rows = actual class, columns = predicted class
cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:")
print(cm)

# Overall accuracy in percentage
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy * 100, "%")

# Precision, recall and F1-score for every class
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))
