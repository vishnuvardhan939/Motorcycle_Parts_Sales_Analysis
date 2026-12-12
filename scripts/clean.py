import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("D:\internship\motorcycle_part_sales\motorcycle_part_sales_.csv")

# Step 2: Inspect dataset
print("Dataset Info:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nFirst 5 Rows:")
print(df.head())

# Step 3: Handle missing values
df = df.fillna({
    'Quantity': 0,
    'Unit Price': 0,
    'Discount': 0,
    'Returns': 0,
    'Product_Category': 'Unknown',
    'Warehouse_ID': 'Unknown'
})

# Step 4: Remove duplicates
df = df.drop_duplicates()

# Step 5: Standardize column names
df.columns = df.columns.str.strip().str.replace(" ", "_").str.lower()

# Step 6: Create NetRevenue column
df['netrevenue'] = (df['quantity'] * df['unit_price']) - df['discount'] - (df['returns'] * df['unit_price'])

# Step 7: Convert Date column to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Step 8: Create Month-Year column
df['month_year'] = df['date'].dt.to_period('M')

# Step 9: Save cleaned dataset
df.to_csv("motorcycle_part_sales_cleaned.csv", index=False)
print("✅ Cleaned dataset saved as motorcycle_part_sales_cleaned.csv")
