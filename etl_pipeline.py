import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sqlite3
# Create output directories if they dont exist
os.makedirs("output",exist_ok=True)
os.makedirs("visualizations",exist_ok=True)

# =======================================
# STAGE 1: EXTRACT
# =======================================

df = pd.read_csv("data/raw_sales.csv");

print("Original Dataset Shape:",df.shape);

#=======================================
# STAGE 2: TRANSFORM
#=======================================

# Step 1: Create a working copy
df = df.copy()

# Step 2: Remove unessary spaces from column names
df.columns = df.columns.str.strip()

# Step 3: Check missing values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum());

# Step 4: Handle missing numeric values

numeric_cols = ["Sales","Quantity","Discount","Profit"];

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col],errors="coerce")
    df[col] = df[col].fillna(df[col].median())

# Step 5: Handle missing categorical values
categorical_cols =[
    "Ship Mode","Segment","Country","City",
    "State","Region","Category","Sub_Category"
]

for col in categorical_cols:
    mode_value = df[col].mode()
    if not mode_value.empty:
        df[col] = df[col].fillna(mode_value[0])
    df[col] = df[col].astype("string").str.strip()

# Step 6: Remove duplicate records
duplicate_count = df.duplicated().sum()

print("\nNumber of Duplicate Records:",duplicate_count)

df = df.drop_duplicates();

print("Duplicates Removed Successfully")

# Step 7: Convert Postal Code to a Atring
# Postal codes are identifiers,not numerical measurements.
df["Postal Code"] = df["Postal Code"].astype("Int64").astype("string")

# =======================================
# FEATURE ENGINEERING
# =======================================

# Step 8: Calculate profit margin percentage

df["Profit_Margin_Pct"] = np.where(df["Sales"]>0,
                                   (df["Profit"]/df["Sales"])*100,
                                   0)


# Calculate sales per unit
df["Sales_Per_Unit"] = np.where(
    df["Quantity"]>0,
    df["Sales"]/df["Quantity"],
    0
);

# Step 10: Categorize discount levels
conditions = [
    df["Discount"] ==0,
    df["Discount"] <= 0.20,
    df["Discount"] > 0.20
]

choices = ["No discount","Low Discount","High Discount"]

df["Discount_Level"] = np.select(
    conditions,
    choices,
    default = "Unknown"
)

# =======================================
# DATA QUALITY VALIDATION
# =======================================

print("\nDATA QUALITY REPORT")

print("Missing Values After Cleaning:",
      df.isnull().sum().sum())

print("Remaining Duplicate Records:",
      df.duplicated().sum())

print("Negative Sales Records:",
      (df["Sales"]<0).sum())

print("Invalid Quantity Records:",
     (df["Quantity"] <=0).sum());

print("Invalid Discount Records:",
      ((df["Discount"]<0)|(df["Discount"]>1)).sum()
      )

# =======================================
# DISPLAY TRANSFORMED DATA
# =======================================

print("\nTRANSFORMED DATA")
print(df.head())

print("\nTRANSFORMED DATA SHAPE:",df.shape)

# Save cleaned dataset
df.to_csv("output/cleaned_sales_data.csv",index=False)

print("\n Cleaned dataset saved successfully !")

# =======================================
# STAGE 3: EXPLORATORY DATA ANALYSIS (EDA)
# =======================================

print("\n===================EXPLORATORY DATA ANALYSIS (EDA)===================")

# 1. Basic dataset information
print("\nDataset Shape:",df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# 2. Statistical summary
print("\nStatistical Summary:");
print(df.describe())

#3. Sales analysis
print("\nTotal Sales:",df["Sales"].sum())
print("Average Sales:",df["Sales"].mean())

# 4. Profit analysis
print("\nTotal Profit:",df["Profit"].sum())
print("Average Profit:",df["Profit"].mean())

#5. Category-wise sales
print("\nCategory-wise Sales:")
print(
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# Region-wise Sales
print("\nRegion-wise Sales:")
print(
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# 7. Discount-level analysis
print("\nDiscount Level Distribution:")
print(df["Discount_Level"].value_counts())

# =======================================
# EDA VISUALIZATIONS
# =======================================

# 1. Sales Distribution - Histogram

plt.figure(figsize=(8,5))

sns.histplot(df["Sales"],bins=50,kde=True)

plt.title("Distribution of Sales")
plt.xlabel("Sales")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("visualizations/sales_distribution.png")
plt.show()

# 2. Profit Distribution - Boxplot

plt.figure(figsize=(8,5))

sns.boxplot(x=df["Profit"])
plt.title("Profit Distribution and Outliers")
plt.savefig("visualizations/profit_boxplot.png")
plt.show()

# 3. Relationship between Sales and Profit

plt.figure(figsize=(8,5))

sns.scatterplot(
    data = df,
    x="Sales",
    y="Profit",
    alpha=0.5
)

plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")

plt.tight_layout()
plt.savefig("visualizations/sales_vs_profit.png")
plt.show()

# Category-wise Sales

plt.figure(figsize=(8,5))

category_sales = df.groupby("Category")["Sales"].sum().reset_index()
sns.barplot(
    data=category_sales,
    x="Category",
    y="Sales"
)

plt.title("Total Sales by Category")
plt.xlabel("Product Category");
plt.ylabel("Total Sales");

plt.tight_layout()
plt.savefig("visualizations/category_sales.png")
plt.show()

# 5. Region - wise Sales

plt.figure(figsize=(8,5))

region_sales = df.groupby("Region")["Sales"].sum().reset_index()

sns.barplot(
    data=region_sales,
    x="Region",
    y="Sales"
)

plt.title("Total Sales by Region");
plt.xlabel("Region");
plt.ylabel("Total Sales");

plt.tight_layout()
plt.savefig("visualizations/region_sales.png")
plt.show()

print("\n All EDA visualizations generated succesfully")



# ==========================================
# OUTLIER DETECTION USING IQR
# ==========================================

Q1 = df["Profit"].quantile(0.25)
Q3 = df["Profit"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[
    (df["Profit"] < lower_bound) |
    (df["Profit"] > upper_bound)
]

print("\nOUTLIER ANALYSIS")

print("Lower Bound:", lower_bound)
print("Upper Bound:", upper_bound)
print("Number of Potential Profit Outliers:", len(outliers))

# ============================================
# CORRELATION ANALYSIS
# ============================================

print("\nCORRELATION ANALYSIS")

# Select numerical columns relavent to sales analysis
numeric_data = df[[
    "Sales",
    "Quantity",
    "Discount",
    "Profit",
    "Profit_Margin_Pct",
    "Sales_Per_Unit"
]]

# Calculation correlation 

correlation_matrix = numeric_data.corr()
print("\nCorrelation Matrix:")
print(correlation_matrix)

# Visualize correlation using a heatmap
plt.figure(figsize=(10,7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.show()

print("\nCorrelation heatmap generated successfully!")

# ==========================================
# STAGE 4: LOAD DATA INTO SQLITE
# ==========================================

# CONNECT TO SQLITE DATABSE

connection = sqlite3.connect("output/retail_sales.db")

# Load cleaned DataFrame into a database

df.to_sql(
    "sales",
    connection,
    if_exists="replace",
    index=False
)

print("\n Data is loaded into SQLite successfully !");

# Verify number of records

cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM sales")

record_count = cursor.fetchone()[0]

print("Records stored in database:",record_count)

# Query total sales and profit
cursor.execute(
    """
       SELECT 
        SUM(Sales),
       SUM(Profit) 
       FROM sales
"""
)

result = cursor.fetchone()

print("Total Sales from Database:",result[0])
print("Total Profit from Datbase:",result[1])

# Close database connection

connection.close()

print("Database connection closed successfully")

