import pandas as pd


df=pd.read_csv("emp.csv")
print(df)
# df["Salary"]=[1000,1,1,1] #Add new coloumn

df["Age"]=10
print(df)

# df["Age"]=df["Age"]+1 # Update existing value

# df=df.drop("Age",axis=1) #drop age column and axis=1 representing column

# df=df.drop(["Name","Age"],axis=1)

# df=df.drop(0,axis=0) #delete row 1 and axis=0 representing row

# print(df)

