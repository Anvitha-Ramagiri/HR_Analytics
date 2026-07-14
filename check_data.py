import pandas as pd

df = pd.read_csv("output/cleaned_hr_data.csv")

print(df.dtypes)

print("\nUnique values in Attrition:")
print(df["Attrition"].unique())

print("\nObject columns:")
print(df.select_dtypes(include=["object"]).columns.tolist())