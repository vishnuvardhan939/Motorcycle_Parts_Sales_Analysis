import pandas as pd
import random
from datetime import datetime, timedelta

# Parameters
num_rows = 10000
warehouses = ["WH1", "WH2", "WH3"]
categories = ["Engine Parts", "Brake Systems", "Tires", "Accessories"]
products = {
    "Engine Parts": ["Spark Plug", "Oil Filter", "Piston", "Carburetor"],
    "Brake Systems": ["Brake Pad", "Disc Rotor", "Brake Fluid", "Caliper"],
    "Tires": ["Front Tire", "Rear Tire", "Tubeless Tire"],
    "Accessories": ["Helmet", "Gloves", "Jacket", "Boots"]
}
locations = ["Bangalore", "Mumbai", "Delhi", "Chennai", "Hyderabad"]

# Generate rows
data = []
start_date = datetime(2025, 1, 1)
for i in range(num_rows):
    date = start_date + timedelta(days=random.randint(0, 365))
    warehouse = random.choice(warehouses)
    category = random.choice(categories)
    product = random.choice(products[category])
    quantity = random.randint(5, 100)
    unit_price = round(random.uniform(10, 200), 2)
    discount = round(random.uniform(0, 50), 2)
    returns = random.randint(0, 5)
    location = random.choice(locations)
    
    data.append([i+1001, date.strftime("%Y-%m-%d"), warehouse, category, product,
                 quantity, unit_price, discount, returns, location])

# Create DataFrame
df = pd.DataFrame(data, columns=["Sale_ID","Date","Warehouse_ID","Product_Category",
                                 "Product_Name","Quantity","Unit_Price","Discount","Returns","Location"])

# Save to CSV
df.to_csv("motorcycle_part_sales_10000.csv", index=False)
