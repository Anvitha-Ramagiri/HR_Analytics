import os
import pandas as pd
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# Load dataset
df = pd.read_csv("output/cleaned_hr_data.csv")

summary = df.describe(include="all").to_string()

prompt = f"""
You are an HR Data Analyst.

Analyze the following HR dataset summary and provide:

1. Employee Attrition Insights
2. Department Insights
3. Salary Insights
4. Overtime Insights
5. Employee Satisfaction Insights
6. Business Recommendations

Dataset Summary:
{summary}
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print("=" * 60)
print("AI HR INSIGHTS")
print("=" * 60)
print(response.text) 

# Save AI insights
with open("output/ai_insights.txt", "w", encoding="utf-8") as file:
    file.write(response.text)

print("\nAI insights saved to output/ai_insights.txt")