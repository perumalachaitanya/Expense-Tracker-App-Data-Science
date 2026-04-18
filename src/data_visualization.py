import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("🚀 Starting EDA & Visualization...")

# Load cleaned dataset
df = pd.read_csv("data/cleaned_expenses.csv")

# Convert Date again (safety)
df['Date'] = pd.to_datetime(df['Date'])

# Set style
sns.set(style="whitegrid")

# -----------------------------
# 1. Category-wise Spending
# -----------------------------
category_sum = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))
sns.barplot(x=category_sum.index, y=category_sum.values)
plt.title("Total Spending by Category")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/category_spending.png")
plt.show()

# -----------------------------
# 2. Expense Distribution (Pie)
# -----------------------------
expense_df = df[df['Type'] == 'Expense']
category_expense = expense_df.groupby('Category')['Amount'].sum()

plt.figure(figsize=(7,7))
plt.pie(category_expense, labels=category_expense.index, autopct='%1.1f%%')
plt.title("Expense Distribution")

plt.savefig("outputs/pie_chart.png")
plt.show()

# -----------------------------
# 3. Monthly Trend
# -----------------------------
df['Month_Num'] = df['Date'].dt.month

monthly_expense = df[df['Type'] == 'Expense'].groupby('Month_Num')['Amount'].sum()
monthly_income = df[df['Type'] == 'Income'].groupby('Month_Num')['Amount'].sum()

plt.figure(figsize=(10,5))
monthly_expense.plot(label="Expense", marker='o')
monthly_income.plot(label="Income", marker='o')

plt.title("Monthly Income vs Expense")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.grid()

plt.savefig("outputs/monthly_trend.png")
plt.show()

# -----------------------------
# 4. Transactions by Weekday
# -----------------------------
plt.figure(figsize=(8,4))
sns.countplot(x='Weekday', data=df,
              order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])

plt.title("Transactions by Weekday")

plt.savefig("outputs/weekday.png")
plt.show()

print("✅ All visualizations created and saved!")