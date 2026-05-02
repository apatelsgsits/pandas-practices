import pandas as pd


df=pd.read_csv("employee_null.csv")
print(df)
print("==============================")
# print("-------isnull----------")
# print(df.isnull()) #to know the missed data in the from of true value
# print("-------notnull----------")
# print(df.notnull()) #to know the missed data in the from of False value
# print("-----------------")
# print(df.isnull().sum())
# print(df.notnull().sum())

#dropna 
# print("================dropna=====================")
# print(df.dropna()) # if  row contains null will drop row  
# print("===========dropna how=all===============")
# print(df.dropna(how="all")) # if entire  row constain all null it will drop the row 

# print(df.dropna(subset=["Age","Name"])) # drop only row whare age is null and Name

print("================FillNa=============")
# print(df.fillna(0)) # fill missed value with zero in all rows
# df["Age"]=df["Age"].fillna(df["Age"].mean())
# print(df)

# print(df.ffill())
# print(df.bfill())