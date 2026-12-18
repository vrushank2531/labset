# Question 14 - Principal Component Analysis (PCA) on Iris
# PCA is an unsupervised dimensionality reduction technique (ignores labels)

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Load the Iris dataset
iris = load_iris()

# Standardize features (mean 0, variance 1) - PCA is sensitive to feature scale
X = StandardScaler().fit_transform(iris.data)
y = iris.target                      # labels used only for colouring the plot

# Project the 4 features onto the 2 directions with the most variance
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

print("Original Shape:", iris.data.shape)  # (150, 4)
print("Reduced Shape:", X_pca.shape)       # (150, 2)

# Scatter plot of the two principal components, one colour per class
for i in range(3):
    plt.scatter(X_pca[y == i, 0], X_pca[y == i, 1], label=iris.target_names[i])

plt.xlabel("PC1")
plt.ylabel("PC2")
plt.legend()
plt.show()
