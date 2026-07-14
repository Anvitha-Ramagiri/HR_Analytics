import pandas as pd

# Load dataset
df = pd.read_csv("data/WA_Fn-UseC_-HR-Employee-Attrition.csv")


print("HR Analytics Dataset")

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Remove constant columns
constant_cols = ["EmployeeCount", "Over18", "StandardHours"]
df.drop(columns=constant_cols, inplace=True)

# Create Age Group
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[18, 25, 35, 45, 55, 65],
    labels=["18-25", "26-35", "36-45", "46-55", "56-65"]
)

# Create Income Category
df["IncomeCategory"] = pd.cut(
    df["MonthlyIncome"],
    bins=[0, 3000, 7000, 12000, 25000],
    labels=["Low", "Medium", "High", "Very High"]
)

# Create Experience Group
df["ExperienceGroup"] = pd.cut(
    df["YearsAtCompany"],
    bins=[-1, 2, 5, 10, 20, 50],
    labels=["0-2", "3-5", "6-10", "11-20", "20+"]
)

# Save cleaned data
df.to_csv("output/cleaned_hr_data.csv", index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned file saved in output/cleaned_hr_data.csv")