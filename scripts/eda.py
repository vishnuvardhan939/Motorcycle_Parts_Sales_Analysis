import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load cleaned dataset
df = pd.read_csv("D:\internship\motorcycle_part_sales\motorcycle_part_sales_cleaned.csv")

# Step 2: Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Step 3: Distribution of NetRevenue
plt.figure(figsize=(8,5))
sns.histplot(df['netrevenue'], bins=30, kde=True, color='blue')
plt.title("Distribution of Net Revenue")
plt.xlabel("Net Revenue")
plt.ylabel("Frequency")
plt.show()

# Step 4: Revenue trend over time
plt.figure(figsize=(10,6))
df.groupby('month_year')['netrevenue'].sum().plot(kind='line', marker='o', color='green')
plt.title("Monthly Net Revenue Trend")
plt.xlabel("Month-Year")
plt.ylabel("Total Net Revenue")
plt.xticks(rotation=45)
plt.show()

# Step 5: Top product categories by revenue
plt.figure(figsize=(10,6))
df.groupby('product_category')['netrevenue'].sum().sort_values(ascending=False).head(10).plot(kind='bar', color='orange')
plt.title("Top Product Categories by Net Revenue")
plt.xlabel("Product Category")
plt.ylabel("Total Net Revenue")
plt.show()

# Step 6: Warehouse performance
plt.figure(figsize=(10,6))
df.groupby('warehouse_id')['netrevenue'].sum().sort_values(ascending=False).plot(kind='bar', color='purple')
plt.title("Warehouse-wise Net Revenue")
plt.xlabel("Warehouse ID")
plt.ylabel("Total Net Revenue")
plt.show()
