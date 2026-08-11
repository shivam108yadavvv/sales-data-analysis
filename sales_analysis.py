import pandas as pd 
import matplotlib.pyplot as plt
#load the dataset
data=pd.read_excel("sales_data.xlsx")
print(data)
print("\nfirst 5 rows:")
print(data.head())#it print the first 5 rows 
print("\ndataset shape:")
print(data.shape)#it tell the number of rows and columns 
print("\ncolumn names:")
print(data.columns)#it gives name of columns 
print("\nmissing values:")
print(data.isnull().sum())#Checks every cell Counts how many empty cells there are in each column.
print("\nStatistical summary:")
print(data.describe())#give the statistics 
#Revenue by Product
product_revenue=data.groupby("Product")["Revenue"].sum()
print("\nRevenue by Product:")
print(product_revenue)
highest_product=product_revenue.idxmax()
print("highest revenue product ",highest_product)#tell the highest revenue product 
#Revenue by Region
region_revenue=data.groupby("Region")["Revenue"].sum()
print("\nRevenue by Region:")
print(region_revenue)#Which region generated the highest revenue?
#Quantity sold by Product
product_quantity = data.groupby("Product")["Quantity"].sum()
print("\nQuantity sold by product:")
print(product_quantity)
#Product Revenue Visualization
product_revenue.plot(kind="bar")#Creates a bar chart using the product revenue we calculated earlier.

plt.title("Revenue by Product")#Adds the graph title.
plt.xlabel("Product")#Labels the horizontal axis.
plt.ylabel("Revenue (₹)")#Labels the vertical axis.
plt.xticks(rotation=0)#Keeps the product names straight instead of tilted.
plt.tight_layout()
plt.savefig("revenue_by_product.png")#this will save the img of graph 
plt.show()
#monthly revenue analyse sale over time
data["Month"] = data["Date"].dt.to_period("M")
monthly_revenue = data.groupby("Month")["Revenue"].sum()
print("\nMonthly Revenue:")
print(monthly_revenue)
#Monthly revenue visualization
monthly_revenue.plot(kind="line", marker="o")
#Create a monthly revenue graph
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")

plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.show()
#revenue by category
category_revenue = data.groupby("Category")["Revenue"].sum()
print("\nRevenue by category:")
print(category_revenue)
#Let's create the category revenue visualization graph
category_revenue.plot(kind="bar")
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("revenue_by_category.png")
plt.show()
