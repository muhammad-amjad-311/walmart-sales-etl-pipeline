import pandas as pd

df=pd.read_csv("data/Walmart_Sales.csv")

df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")
print("Information of dataset")
print(df.info())


print("First  5 rows ")
print(df.head())

print("Duplicates")
print(df.duplicated().sum())


print("Total null values")
print(df.isnull().sum())

print("\nData Quality Check")

print("Minimum Weekly Sales:", df["Weekly_Sales"].min())
print("Maximum Weekly Sales:", df["Weekly_Sales"].max())

print("Minimum Date:", df["Date"].min())
print("Maximum Date:", df["Date"].max())

print("Negative Sales:", (df["Weekly_Sales"] < 0).sum())

print("Duplicate Store-Date Records:",
      df.duplicated(subset=["Store", "Date"]).sum())


print("Total Stores:", df["Store"].nunique())

print("Holiday Flag Values:")
print(df["Holiday_Flag"].unique())



print("Only selected columns are showed")

sales_data = df[["Store", "Date", "Weekly_Sales"]]

print(sales_data.head())

df["Sales_Million"] = df["Weekly_Sales"] / 1000000

print(df[["Weekly_Sales", "Sales_Million"]].head())