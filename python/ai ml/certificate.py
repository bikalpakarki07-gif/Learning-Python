
# CUSTOMER PURCHASE PREDICTION


# 1. Import Required Libraries
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


# 2. Create the DataFrame
data = {
    "Age": [
        22, 25, 30, 35, 40,
        45, 50, 23, 28, 33,
        38, 42, 48, 52, 27,
        31, 36, 41, 46, 55
    ],
    
    "Income": [
        25000, 30000, 35000, 45000, 50000,
        60000, 70000, 28000, 32000, 40000,
        48000, 55000, 65000, 75000, 33000,
        38000, 47000, 58000, 68000, 80000
    ],
    
    "SpendingScore": [
        75, 80, 65, 60, 55,
        50, 40, 85, 70, 65,
        55, 50, 45, 35, 75,
        70, 60, 50, 45, 30
    ],
    
    "Purchased": [
        1, 1, 1, 1, 0,
        0, 0, 1, 1, 1,
        0, 0, 0, 0, 1,
        1, 1, 0, 0, 0
    ]
}


df = pd.DataFrame(data)



# 3. Explore the Dataset


print("First 5 rows of the dataset:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())



# 4. Visualize Income vs Spending Score


plt.figure(figsize=(8, 6))

# Customers who did not purchase
plt.scatter(
    df[df["Purchased"] == 0]["Income"],
    df[df["Purchased"] == 0]["SpendingScore"],
    label="Not Purchased (0)",
    marker="o"
)

# Customers who purchased
plt.scatter(
    df[df["Purchased"] == 1]["Income"],
    df[df["Purchased"] == 1]["SpendingScore"],
    label="Purchased (1)",
    marker="x"
)

plt.title("Income vs Spending Score")
plt.xlabel("Income")
plt.ylabel("Spending Score")
plt.legend()
plt.grid(True)

plt.show()


# 5. Select Features and Target


# Features
X = df[["Age", "Income", "SpendingScore"]]

# Target
y = df["Purchased"]



# 6. Split Training and Testing Data


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 7. Train Logistic Regression Model


model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)



# 8. Make Predictions


y_pred = model.predict(X_test)

print("\nActual Values:")
print(list(y_test))

print("\nPredicted Values:")
print(list(y_pred))


# 9. Calculate Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy)
print("Accuracy Percentage:", accuracy * 100, "%")



# 10. Visualize Actual vs Predicted Values


plt.figure(figsize=(8, 5))

plt.plot(
    range(len(y_test)),
    y_test.values,
    marker="o",
    label="Actual"
)

plt.plot(
    range(len(y_pred)),
    y_pred,
    marker="x",
    linestyle="--",
    label="Predicted"
)

plt.title("Actual vs Predicted Customer Purchase")
plt.xlabel("Test Sample")
plt.ylabel("Purchased (0 = No, 1 = Yes)")
plt.yticks([0, 1])
plt.legend()
plt.grid(True)

plt.show()



# 11. Predict for a New Customer


new_customer = pd.DataFrame({
    "Age": [30],
    "Income": [30000],
    "SpendingScore": [82]
})

prediction = model.predict(new_customer)

print("\nNew Customer Prediction:")

if prediction[0] == 1:
    print("The customer is likely to PURCHASE the product.")
else:
    print("The customer is NOT likely to purchase the product.")