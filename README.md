# Sales Data Analysis

## Project Overview

This project analyzes sales data using Python, Pandas, Excel, and Matplotlib to identify revenue trends and generate useful business insights.

The analysis focuses on product performance, regional revenue, monthly revenue trends, sales quantity, and category performance.

## Tools & Technologies

* Python
* Pandas
* Matplotlib
* Microsoft Excel
* VS Code

## Dataset

The dataset contains sales transaction information including:

* Date
* Product
* Category
* Region
* Quantity
* Unit Price
* Revenue

Revenue is calculated using:

**Revenue = Quantity × Unit Price**

## Analysis Performed

The project includes:

1. Loading and reading Excel data using Pandas
2. Checking the dataset structure
3. Checking for missing values
4. Generating descriptive statistics
5. Analyzing revenue by product
6. Analyzing revenue by region
7. Analyzing quantity sold by product
8. Analyzing monthly revenue
9. Analyzing revenue by category
10. Creating visualizations using Matplotlib

## Key Insights

* Laptop generated the highest revenue at **₹3,85,000**.
* Mouse had the highest sales quantity with **45 units sold**.
* North generated the highest regional revenue at **₹2,68,000**.
* February recorded the highest monthly revenue at **₹2,25,000**.
* Electronics generated the highest category revenue at **₹4,93,000**.

## Visualizations

The project generates the following charts:

* Revenue by Product
* Monthly Revenue Trend
* Revenue by Category

## Project Structure

```text
Sales_Data_Analysis/
│
├── sales_data.xlsx
├── sales_analysis.py
├── revenue_by_product.png
├── monthly_revenue.png
├── revenue_by_category.png
└── README.md
```

## How to Run

### 1. Install required libraries

```bash
pip install pandas openpyxl matplotlib
```

### 2. Run the Python script

```bash
python sales_analysis.py
```

The analysis results will be displayed in the terminal and the visualizations will be saved as PNG files.

## Learning Outcomes

Through this project, I practiced:

* Data loading and exploration
* Data cleaning and validation
* Grouping and aggregation using Pandas
* Basic statistical analysis
* Data visualization
* Extracting business insights from data
* Working with Excel data using Python
