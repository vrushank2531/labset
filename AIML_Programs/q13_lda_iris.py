# Question 13 - Linear Discriminant Analysis (LDA) on Iris
# LDA is a supervised dimensionality reduction technique (uses class labels)

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

# Load the Iris dataset (4 features, 3 classes)
iris = load_iris()
X = iris.data
y = iris.target

# Reduce 4 features to 2 discriminants that best separate the classes
lda = LinearDiscriminantAnalysis(n_components=2)
X_lda = lda.fit_transform(X, y)      # needs y because LDA is supervised

print("Original Shape:", X.shape)    # (150, 4)
print("Reduced Shape:", X_lda.shape)  # (150, 2)

# Plot each class (0, 1, 2) in a different colour
for i in range(3):
    plt.scatter(
        X_lda[y == i, 0], X_lda[y == i, 1],
        label=iris.target_names[i]
    )

plt.xlabel("LD1")
plt.ylabel("LD2")
plt.title("LDA - Iris Dataset")
plt.legend()
plt.show()
