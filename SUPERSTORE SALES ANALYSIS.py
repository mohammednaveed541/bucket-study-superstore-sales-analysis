# -------------------------------------------
# SUPERSTORE SALES ANALYSIS – PROJECT 2
# -------------------------------------------

# 📌 Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("classic")

# 📌 Step 2: Load Dataset
df = pd.read_csv("superstore_sales.csv")
df.head()

# 📌 Step 3: Dataset Overview
print(df.info())
print(df.describe())
df.isnull().sum()

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# 📌 Step 4: Feature Engineering
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Quarter'] = df['Order Date'].dt.quarter

# 📌 Step 5: KPI Calculations
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_discount = df['Discount'].mean()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Average Discount:", avg_discount)

# 📌 Step 6: Sales Trend Analysis
monthly_sales = df.groupby(['Year', 'Month'])['Sales'].sum().reset_index()

plt.figure(figsize=(10,5))
plt.plot(monthly_sales['Sales'])
plt.title("Monthly Sales Trend")
plt.xlabel("Month Index")
plt.ylabel("Sales")
plt.show()

# 📌 Step 7: Region-wise Sales & Profit
region_sales = df.groupby("Region")['Sales'].sum()
region_profit = df.groupby("Region")['Profit'].sum()

plt.figure(figsize=(8,5))
region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.show()

plt.figure(figsize=(8,5))
region_profit.plot(kind='bar', color='gray')
plt.title("Profit by Region")
plt.ylabel("Profit")
plt.show()

# 📌 Step 8: Category & Sub-category Performance
category_sales = df.groupby("Category")['Sales'].sum()
subcategory_sales = df.groupby("Sub-Category")['Sales'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.ylabel("Sales")
plt.show()

plt.figure(figsize=(12,5))
subcategory_sales.plot(kind='bar')
plt.title("Sales by Sub-Category")
plt.ylabel("Sales")
plt.show()

# 📌 Step 9: Discount Impact on Profit
plt.figure(figsize=(7,5))
sns.scatterplot(x=df['Discount'], y=df['Profit'])
plt.title("Discount Impact on Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.show()

# 📌 Step 10: Shipping Mode Analysis
shipping_sales = df.groupby("Ship Mode")['Sales'].sum()
shipping_profit = df.groupby("Ship Mode")['Profit'].sum()

plt.figure(figsize=(7,5))
shipping_sales.plot(kind='bar')
plt.title("Sales by Shipping Mode")
plt.ylabel("Sales")
plt.show()

plt.figure(figsize=(7,5))
shipping_profit.plot(kind='bar')
plt.title("Profit by Shipping Mode")
plt.ylabel("Profit")
plt.show()

# -------------------------------------------
# END OF ANALYSIS
# -------------------------------------------
