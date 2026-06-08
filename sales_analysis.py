import pandas as pd

data = {
    "Product": ["Laptop", "Phone", "Tablet", "Laptop", "Phone"],
    "City": ["Chennai", "Salem", "Coimbatore", "Salem", "Chennai"],
    "Quantity": [5, 10, 3, 2, 7],
    "Price": [50000, 20000, 30000, 50000, 20000]
}

df = pd.DataFrame(data)

df["Revenue"] = df["Quantity"] * df["Price"]

print("\nSales Data:")
print(df)

total_revenue = df["Revenue"].sum()

print(f"\nTotal Revenue: {total_revenue}")

city_revenue = df.groupby("City")["Revenue"].sum()

print("\nRevenue by City:")
print(city_revenue)

product_revenue = df.groupby("Product")["Revenue"].sum()

print("\nRevenue by Product:")
print(product_revenue)
