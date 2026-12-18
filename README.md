# Retail Sales ETL & Analytics Pipeline

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python. It processes retail sales data, performs data cleaning and feature engineering, conducts Exploratory Data Analysis (EDA), generates visualizations, and stores the transformed dataset in an SQLite database.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQLite
- Git and GitHub

## Project Workflow

### 1. Extract
- Reads retail sales data from a CSV file.
- Inspects dataset dimensions, columns, and data types.

### 2. Transform
- Handles missing values.
- Removes duplicate records.
- Converts postal codes into string identifiers.
- Creates additional features:
  - Profit Margin Percentage
  - Sales Per Unit
  - Discount Level
- Performs data quality validation.

### 3. Exploratory Data Analysis
- Calculates descriptive statistics.
- Analyses sales by category and region.
- Examines discount distributions.
- Detects potential outliers using the IQR method.
- Performs correlation analysis.
- Generates visualizations using Matplotlib and Seaborn.

### 4. Load
- Loads the cleaned dataset into an SQLite database.
- Creates a `sales` table.
- Verifies record counts and aggregate sales and profit.

## Key Results

- Original records: 9,994
- Duplicate records removed: 17
- Cleaned records: 9,977
- Total sales: $2,296,195.81
- Total profit: $286,242.20
- Potential profit outliers detected: 1,881

## Project Structure

```text
Retail-Sales-ETL-Pipeline/
│
├── data/
│   └── raw_sales.csv
│
├── output/
│   ├── cleaned_sales.csv
│   └── retail_sales.db
│
├── visualizations/
│   ├── sales_distribution.png
│   ├── profit_boxplot.png
│   ├── sales_vs_profit.png
│   ├── category_sales.png
│   ├── region_sales.png
│   └── correlation_heatmap.png
│
├── etl_pipeline.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

1. Clone the repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure the input dataset is available at `data/raw_sales.csv`.
4. Run the pipeline:

```bash
python etl_pipeline.py
```

The cleaned dataset, visualizations, and SQLite database will be generated in their respective folders.

## Conclusion

This project demonstrates the implementation of a complete data engineering workflow, combining data extraction, cleaning, transformation, exploratory analysis, visualization, and database loading.
