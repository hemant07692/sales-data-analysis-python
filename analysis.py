import pandas as pd

path = r'C:\Users\DELL\Desktop\Data science project\superstore.csv'

data = pd.read_csv(path, encoding='latin1')

print(data.head())

# data information

print(data.info())

#Total sales calculation
print("Total Sales:",data['Sales'].sum())

#Sales by category
print(data.groupby("Category")['Sales'].sum())

#Top selling products
print(data.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head())

#Total profit
print("Total Profit:")
print(data['Profit'].sum())

#Profit by category
profit_category = data.groupby('Category')['Profit'].sum()
print(profit_category)

#Sales by category
sales_category = data.groupby('Category')['Sales'].sum()
print(sales_category)

#Graph
import matplotlib.pyplot as plt

sales_category.plot(kind='bar')

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.show()

#Loss making product
loss_products = data.groupby('Product Name')['Profit'].sum().sort_values()

print("Loss making products:")
print(loss_products.head(10))

#Region wise sales
region_sales = data.groupby('Region')['Sales'].sum()

print(region_sales)

#Top customer
top_customers = data.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False)

print(top_customers.head(10))

#Graph
profit_category.plot(kind='bar')

plt.title("Profit by Category")
plt.show()

region_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Sales by Region")
plt.show()

region_sales.plot(kind='pie', autopct='%1.1f%%')

plt.title("Sales by Region")
plt.show()

data.to_csv("cleaned_superstore.csv", index=False)

print("Cleaned file saved successfully")





