import pandas as pd

print("🚀 Starting Data Cleaning...")

# Load dataset
df = pd.read_csv("data/expenses.csv")

# -----------------------------
# 1. Remove duplicates
# -----------------------------
df = df.drop_duplicates()

print("\n✅ Duplicates removed")

# -----------------------------
# 2. Check missing values
# -----------------------------
print("\n❓ Missing Values Before:")
print(df.isnull().sum())

# Drop rows with critical missing values
df = df.dropna(subset=['Date', 'Category', 'Amount', 'Type'])

print("\n✅ Missing values handled")

# -----------------------------
# 3. Convert data types
# -----------------------------
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')

# -----------------------------
# 4. Standardize text
# -----------------------------
df['Category'] = df['Category'].astype(str).str.strip().str.title()
df['Type'] = df['Type'].astype(str).str.strip().str.title()

# -----------------------------
# 5. Feature Engineering
# -----------------------------
df['Month'] = df['Date'].dt.month_name()
df['Day'] = df['Date'].dt.day
df['Weekday'] = df['Date'].dt.day_name()

print("\n📌 Cleaned Data Preview:")
print(df.head())

# -----------------------------
# 6. Save cleaned data
# -----------------------------
df.to_csv("data/cleaned_expenses.csv", index=False)

print("\n💾 Cleaned dataset saved as cleaned_expenses.csv")