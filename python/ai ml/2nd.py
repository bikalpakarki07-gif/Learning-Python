# import numpy as np
# x=np.array([1,2,3,4])
# y=np.array([5,6,7,8])
# print(x[x>2])
# print(y[y>5])
# print(x+y)
# print("mean",x.mean())
# print("median",np.median(x+y))
# print ("standard deviation",np.std(x+y))
# print ("variance",np.var(x+y))
# print("sum",np.sum(x+y))
from statistics import mean

import pandas as pd
data = {"Name": ["ankit kaalu", "omit js", "amit choudhary marry S"], 
        "Age": [20, 21, 70], "Address": ["kalauni", "gulmi", "kolkata"],
        "Phone": [9768344072, 9876543210, 9805449229],
        "married": [False, False, True], "marks": [90, 80, 70]}

df= pd.DataFrame(data)
print(df)
print(df[["Name","Age"]])
print(df["marks"].mean())
print(df["marks"].median())
print(df["marks"].std())
print(df["marks"].max())
print(df["marks"].min())
df["result"]=df["marks"]>=40
print(df["marks"].quantile(0.25))
print(df)
print(df.describe())
meanAge = mean(df["Age"])

