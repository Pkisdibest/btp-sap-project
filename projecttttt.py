import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

# Create total sales column
df["total_sales"] = df["quantity"] * df["price"]

# Print first rows
print("DATA:")
print(df.head())

# Total revenue
total_revenue = df["total_sales"].sum()
print("\nTotal Revenue:", total_revenue)

# Top product
top_product = df.groupby("product")["quantity"].sum().idxmax()
print("Top Product:", top_product)

# City-wise sales
city_sales = df.groupby("city")["total_sales"].sum()
print("\nCity-wise Sales:")
print(city_sales)

# Plot graph
city_sales.plot(kind='bar')
plt.title("City-wise Sales")
plt.xlabel("City")
plt.ylabel("Sales")
plt.show()