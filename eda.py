import pandas as pd 
import matplotlib.pyplot as plt 

#Load cleaned dataset 
df = pd.read_csv("output\cleaned_hr_data.csv") 

print("Exploratory Data Analysis") 

print("\n Dataset Shape:",df.shape)

print("\n Summary Statistics:")
print(df.describe()) 

#1.Attribution Count 
plt.figure(figsize=(6,4)) 
df["Attrition"].value_counts().plot(kind="bar") 
plt.title("Employee Attrition") 
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig("output/attrition_count.png") 
plt.show() 

#2.Department wise Employees
plt.figure(figsize=(7,5)) 
df["Department"].value_counts().plot(kind="bar")
plt.title("Employees by Department") 
plt.xlabel("Department") 
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("output/department.png")
plt.show() 

#3.Gender Distribution
plt.figure(figsize=(5,5))
df["Gender"].value_counts().plot(
    kind = "pie",
    autopct="%1.1f%%"
)
plt.ylabel("")
plt.title("Gender Distribution")
plt.tight_layout()
plt.savefig("output/gender.png")
plt.show() 

#4.Age Distibution 
plt.figure(figsize=(7,4))
plt.hist(df["Age"], bins=10)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Employees")
plt.tight_layout()
plt.savefig("output/age_distribution.png")
plt.show() 

#5.Monthly Income Distribution 
plt.figure(figsize=(7,4))
plt.hist(df["MonthlyIncome"], bins=20)
plt.title("Monthly Income Distribution")
plt.xlabel("Monthly Income")
plt.ylabel("Employees")
plt.tight_layout()
plt.savefig("output/income_distribution.png")
plt.show()

print("\nEDA Completed Successfully!")
print("Charts are saved in the output folder.")