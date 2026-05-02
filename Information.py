# pands
# build on top of numpy
# use for data manupation and analysis
# work on tabular data
# pip install pandas
# pip install openpyxl  


import numpy as np
import pandas as pd

# x=pd.Series([1,2,3,4,5,6,7]) #1D

# print(x)

# y=pd.DataFrame({"Name":["std1","std2"],
#                 "age":[10,20]})# 2D
# print(y)

df=pd.read_csv("Book1.csv")
# print("=========Head===========")
# print(df.head(10))#first 5
# print("==========Tail==========")
# print(df.tail())#last 5
# print(df.info()) #Meta Data 
# print(df.describe())# give count std max min mean

#print(df.shape)
# coloumn =df.columns
# print(list(coloumn))

# print(df.dtypes) #know Coloumn name and type
# print(df["Name"])
# print(df[["Name","Age"]])

# print(df.loc[10])
# print(df.iloc[10])
#print(df["Name"])
print(df[(df["Name"]=="patel") & (df["Age"]==25)])