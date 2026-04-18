import pandas as pd
import numpy as np

print("🚀 Script started...")

# Set seed
np.random.seed(42)

# Generate dates
dates = pd.date_range(start="2024-01-01", periods=60)

# Categories
categories = ["Food", "Travel", "Rent", "Shopping", "Bills", "Entertainment"]

# Types
types = ["Expense", "Income"]

# Generate data
data = {
    "Date": np.random.choice(dates, 200),
    "Category": np.random.choice(categories, 200),
    "Description": np.random.choice(
        ["Groceries", "Uber", "Movie", "Salary", "Shopping", "Electricity"], 200
    ),
    "Amount": np.random.randint(100, 5000, 200),
    "Type": np.random.choice(types, 200, p=[0.85, 0.15])
}

# Create DataFrame
df = pd.DataFrame(data)

# Save file
df.to_csv("data/expenses.csv", index=False)

print("✅ Dataset created successfully!")
print(df.head())