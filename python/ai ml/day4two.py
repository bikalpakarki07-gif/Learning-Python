# Unsupervised Learning
    #    <No labels get all discover grouping the data form on its own>
# Clustering & K-means Clustering:
    # K-means clustering is an unsupervised learning algorithm that groups data points into clusters based on their features. 
    # The algorithm works by initializing a set of cluster centroids, assigning each data point to the nearest centroid, 
 # and then updating the centroids based on the assigned points. This process is repeated until convergence, resulting in distinct
#  clusters that represent patterns in the data. K-means is widely used for market segmentation, image compression, and anomaly detection.

#  Color= cluster
#  tight groups
# seperation between colors
# your job

# Neural Networks:
# Neural networks are a class of machine learning models inspired by the structure and function of the human brain.
#   < Neuron      Weights   Layers >
#   Input,Hidden & output layers

# Activation Functions:
# ReLU (Rectified Linear Unit): ReLU is a widely used activation function that outputs the input directly if it is positive;
#                                                                                                otherwise, it outputs zero. 
# helps mitigate the vanishing gradient problem, making it suitable for deep neural networks. 
#  Sigmoid: The sigmoid function maps input values to a range between 0 and 1, making it useful for binary classification tasks.



#Deep Learning:
# Deep learning is a subset of machine learning that focuses on neural networks with multiple layers (deep architectures).
#                                       Inside- DL   ML    Outside- AI
# Computer vision, natural language processing and generative AI


# →Exercise:
import pandas as pd

data = {
    "CustomerID": [
        1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
        21, 22, 23, 24, 25, 26, 27, 28, 29, 30
    ],

    "AnnualIncome": [
        15, 16, 17, 18, 19, 20, 21, 22, 23, 24,
        45, 48, 50, 52, 55, 58, 60, 62, 65, 68,
        85, 88, 90, 92, 95, 98, 100, 105, 110, 115
    ],

    "SpendingScore": [
        39, 42, 38, 45, 40, 43, 37, 46, 41, 44,
        50, 55, 52, 58, 54, 60, 57, 62, 59, 65,
        75, 80, 78, 82, 77, 85, 81, 88, 84, 90
    ]
}

df = pd.DataFrame(data)

df.to_csv("mall_customers.csv", index=False)

print("Dataset created successfully!")
print(df.head()) 
import pandas as pd
from sklearn.cluster import KMeans
# Step 1: load the dataset
df=pd.read_csv("mall_customers.csv")
# Step 2: select the features to cluster on
X=df[["AnnualIncome","SpendingScore"]]
# Step 3: create and train the K-means model
model =KMeans(n_clusters=3, random_state=42, n_init= 10)
model.fit(X)
# Step 4: Label each customer with their respective cluster
df["Cluster"] = model.labels_
print(df.head())
print("Cluster centers:")
print(model.cluster_centers_)

import matplotlib.pyplot as plt
# Step 5: visualize the customer segments
plt.scatter(df["AnnualIncome"], df["SpendingScore"], c=df["Cluster"], cmap='viridis')
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()
# Step 6: Bonus - a simple classification demo 
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
digits = load_digits()
x_train, x_test, y_train, y_test = train_test_split(digits.data, digits.target, test_size=0.2, random_state=42)
clf= LogisticRegression(max_iter=1000)
clf.fit(x_train, y_train)
print(" Demo clasifier accuracy:", clf.score(x_test, y_test))
