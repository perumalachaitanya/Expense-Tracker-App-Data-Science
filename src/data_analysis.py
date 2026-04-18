import pandas as pd

print("🚀 Starting Data Analysis...")

# Load dataset
df = pd.read_csv("data/expenses.csv")

# 1. Preview data
print("\n📌 First 5 Rows:")
print(df.head())

# 2. Dataset structure
print("\n📊 Dataset Info:")
print(df.info())

# 3. Summary statistics
print("\n📈 Summary Statistics:")
print(df.describe())

# 4. Unique categories
print("\n📋 Unique Categories:")
print(df['Category'].unique())

# 5. Transaction types
print("\n💳 Transaction Types:")
print(df['Type'].unique())

# 6. Check missing values
print("\n❓ Missing Values:")
print(df.isnull().sum())