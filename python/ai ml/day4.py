# machine learning workflow:
# <data-cleaning-training-testing-prediction
# scikit-learn: built-in tools for splitting data and evaluating models / works seamlessly with pandas and numpy
    # *Linear regression: predicts continuous values from one or more input features
# from matplotlib.pylab import logistic
# *logistic regression: that an input belongs to a class or category (binary classification)
# decision trees: splits data into branches to make predictions based on input features
# <evaluation models: Accuracy, MAE, MSE, Confusion Matrix

# ""Build a student score prediction model using linear regression""
import pandas as pd

data = {
    "Study Hours students": [
        2.5, 3.0, 4.5, 5.0, 6.0, 1.5, 2.0, 3.5, 4.0, 5.5,
        6.5, 7.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.5, 1.0, 2.0
    ],
    "Attendance": [
        75, 80, 85, 90, 88, 70, 72, 78, 82, 90,
        95, 92, 68, 76, 84, 86, 93, 96, 65, 70
    ],
    "Score Level": [
        45, 50, 65, 72, 75, 38, 42, 55, 60, 78,
        85, 88, 40, 48, 62, 70, 82, 92, 30, 40
    ]
}

df = pd.DataFrame(data)

df.to_csv("student_scores_clean.csv", index=False)

print(df.head()) 
from sklearn.model_selection import train_test_split    
from sklearn.linear_model import LinearRegression
df=pd.read_csv("student_scores_clean.csv")
X=df[["Study Hours students","Attendance"]]
Y=df["Score Level"]
X_train, X_test, Y_train, Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)
model=LinearRegression()    
model.fit(X_train,Y_train)
print("Model trained successfully!")
from sklearn.metrics import mean_absolute_error, mean_squared_error
# Step 5: Predict on the test set
predictions = model.predict(X_test)
print(predictions)
# Step 6:evaluate how good the predictiion are using MAE and MSE
mae = mean_absolute_error(Y_test, predictions)
mse = mean_squared_error(Y_test, predictions)
print("MAE:", mae)
print("MSE:", mse)  
# Step 7:predict for a brand-new student
new_student = [[6, 90]]
predicted_score = model.predict(new_student)
print("Predicted score:", predicted_score)
