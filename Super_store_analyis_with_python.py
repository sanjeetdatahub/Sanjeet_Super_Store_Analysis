import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tabulate import tabulate

# Function to display DataFrame in grid format
def show_table(data):
    print(tabulate(data, headers='keys', tablefmt='outline', showindex=False)) 
'''
tablefmt='pretty'
tablefmt='psql'
tablefmt='fancy_grid'
tablefmt='simple'
tablefmt='rounded_grid'
tablefmt='heavy_grid'
tablefmt='github'
tablefmt='pipe'
tablefmt='outline'
'''

# Load the dataset
Orders = pd.read_csv('Orders.csv', skiprows=1)
People = pd.read_csv('People.csv')
Returns = pd.read_csv('Returns.csv')

# Show columns and data types
print("Orders DataFrame Columns and Data Types:")
print(Orders.dtypes)

# Update Column Names
Orders.rename(columns={
    'Customer ID': 'Customer_ID',
    'Customer Name': 'Customer_Name',
    'Order Date': 'Order_Date',
    'Order ID': 'Order_ID',
    'Postal Code': 'Postal_Code',
    'Product ID': 'Product_ID',
    'Product Name': 'Product_Name',
    'Row ID': 'Row_ID',
    'Ship Date': 'Ship_Date',
    'Sub-Category': 'Sub_Category',
    'Sales Vs Profit Vs Quantity': 'Sales_Vs_Profit_Vs_Quantity',
    'Ship Mode': 'Ship_Mode'
}, inplace=True)

# Update data types
Orders['Order_Date'] = pd.to_datetime(Orders['Order_Date'])
Orders['Ship_Date'] = pd.to_datetime(Orders['Ship_Date'])

print("\nUpdated Orders Data Types:")
print(Orders.dtypes)

# Rename columns in People and Returns
People.rename(columns={
    'Region (People)': 'Region_of_People'
}, inplace=True)

Returns.rename(columns={
    'Order ID (Returns)': 'Order_ID_Of_Returns'
}, inplace=True)

# Show DataFrames
print("\nOrders DataFrame:")
show_table(Orders.head())

print("\nPeople DataFrame:")
show_table(People.head())

print("\nReturns DataFrame:")
show_table(Returns.head())

# Check null values
print("\nNull Values in Orders:")
print(Orders.isnull().sum())

print("\nNull Values in People:")
print(People.isnull().sum())

print("\nNull Values in Returns:")
print(Returns.isnull().sum())

# Check duplicates
print("\nDuplicate Rows in Orders:")
print(Orders.duplicated().sum())

print("\nDuplicate Rows in People:")
print(People.duplicated().sum())

print("\nDuplicate Rows in Returns:")
print(Returns.duplicated().sum())

# Clean column names
Orders.columns = Orders.columns.str.strip().str.lower().str.replace(' ', '_')

print("\nCleaned Column Names:")
print(Orders.columns)

# Unique values check
print("\nUnique Categories:")
print(Orders['category'].unique())

print("\nUnique Sub Categories:")
print(Orders['sub_category'].unique())

# Describe People DataFrame
print("\nPeople Data Description:")
print(People.describe(include='all'))

# Missing values percentage
missing_percentage = (Orders.isnull().sum() / len(Orders)) * 100

print("\nMissing Values Percentage:")
print(missing_percentage)

# Remove extra spaces
Orders.columns = Orders.columns.str.strip()

# Case standardization
Orders['city'] = Orders['city'].str.title()
Orders['state'] = Orders['state'].str.title()
Orders['country'] = Orders['country'].str.title()

print("\nCity, State, Country Preview:")
show_table(Orders[['city', 'state', 'country']].head())

# Final dataset shape
print("\nDataset Shapes:")
print("Orders Shape:", Orders.shape)
print("People Shape:", People.shape)
print("Returns Shape:", Returns.shape)

# ---------------- ANALYSIS ---------------- #

# Total Sales
total_sales = Orders['sales'].sum()
print("\nTotal Sales:", f"{total_sales:,.2f}")

# Total Quantity
total_quantity = Orders['quantity'].sum()
print("Total Quantity Sold:", f"{total_quantity:,}")

# Total Profit
total_profit = Orders['profit'].sum()
print("Total Profit:", f"{total_profit:,.2f}")

# Total Unique Products
total_products = Orders['product_id'].nunique()
print("Total Unique Products Sold:", total_products)

# City-wise Profit
city_profit = Orders.groupby('city', as_index=False)['profit'].sum()

print("\nCity-wise Total Profit:")
show_table(city_profit)

# Category-wise Sales
category_sales = Orders.groupby('category', as_index=False)['sales'].sum()

print("\nCategory-wise Total Sales:")
show_table(category_sales)

# Sub-Category Wise Sales
sub_category_sales = Orders.groupby('sub_category', as_index=False)['sales'].sum()

print("\nSub-Category Wise Sales:")
show_table(sub_category_sales)

# Region-wise Profit
region_profit = Orders.groupby('region', as_index=False)['profit'].sum()

print("\nRegion-wise Profit:")
show_table(region_profit)

# Top 10 Customers by Sales
top_customers = Orders.groupby('customer_name', as_index=False)['sales'].sum()

top_customers = top_customers.sort_values(by='sales', ascending=False).head(10)

print("\nTop 10 Customers by Sales:")
show_table(top_customers)

# Monthly Sales
Orders['month'] = Orders['order_date'].dt.strftime('%Y-%m')

monthly_sales = Orders.groupby('month', as_index=False)['sales'].sum()

print("\nMonthly Sales:")
show_table(monthly_sales)

# Top 10 Products by Profit
top_products = Orders.groupby('product_name', as_index=False)['profit'].sum()

top_products = top_products.sort_values(by='profit', ascending=False).head(10)

print("\nTop 10 Products by Profit:")
show_table(top_products)

# Display the total profit by month
monthly_profit = Orders.groupby('month', as_index=False)['profit'].sum()
print("\nMonthly Profit:")
show_table(monthly_profit)


# City wise production (city, postal_code,profit, sales) details with table formate
city_details = Orders.groupby(['city', 'postal_code'], as_index=False).agg({'profit': 'sum', 'sales': 'sum'})
print("\nCity-wise Production Details:")
show_table(city_details)

# Top 10 City by production (city, postal_code,profit, sales) details with table formate
top_city = city_details.sort_values(by='profit', ascending=False).head(10)
print("\nTop 10 Cities by Production:")
show_table(top_city)


# Display the total profit by Month wise with line plot
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_profit,
    x='month',
    y='profit',
    marker='o'
)

plt.title('Monthly Profit Over Time')
plt.xlabel('Month')
plt.ylabel('Total Profit')

plt.xticks(rotation=45)

plt.grid()

plt.tight_layout()

#plt.show()

# Cateory wise Total Sales barchat
plt.figure(figsize=(10, 6))

ax = sns.barplot(
    data=category_sales,
    x='category',
    y='sales',
    palette='viridis'
)

# Add labels
for i in ax.containers:
    ax.bar_label(i)

plt.title('Total Sales by Category')

plt.xlabel('Category')

plt.ylabel('Total Sales')

plt.xticks(rotation=45)

plt.tight_layout()

#plt.show()

# Region wise Sales Pie Chart (Donut Chart)

region_sales = Orders.groupby('region')['sales'].sum()

# print(region_sales)

# Create custom labels
labels = []

for region, value in zip(region_sales.index, region_sales):

    percentage = (value / region_sales.sum()) * 100

    labels.append(f'{region}\n{percentage:.1f}%')

# Colors
colors = sns.color_palette('viridis', len(region_sales))

plt.figure(figsize=(8, 8))

plt.pie(
    region_sales,

    labels=labels,

    colors=colors,

    wedgeprops={'width': 0.4},

    startangle=90
)

plt.title('Region Wise Sales Distribution')

#plt.show()


# Category and Sub-Category Wise Sales Horizontal Bar Chart

# Group by category and sub-category to get total sales
category_sub_sales = Orders.groupby(['category', 'sub_category'], as_index=False)['sales'].sum()


#print("\nCategory and Sub-Category Wise Sales:")
#show_table(category_sub_sales)

plt.figure(figsize=(12, 8))

ax = sns.barplot(
    data=category_sub_sales,
    
    y='sub_category',          # Horizontal
    
    x='sales',
    
    hue='category',
    
    palette='viridis'
)

# Add labels
for i in ax.containers:
    ax.bar_label(i, fmt='{:,.0f}')

plt.title('Category and Sub-Category Wise Sales')

plt.xlabel('Sales')

plt.ylabel('Sub Category')

plt.tight_layout()

plt.show()


