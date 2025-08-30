# Monthly Sales Report

This project was developed as part of the "Python and Cursor: Smarter development with AI" course offered by Santander.

## Overview

This project analyzes sales data from a shop to provide insights on:
- Total sales per month
- Best-selling products by quantity
- Top earning products by revenue
- Data visualizations

## Features

### Data Analysis
- **Monthly Sales Analysis**: Groups sales data by month and calculates total quantities and revenue
- **Product Performance**: Analyzes products by quantity sold and revenue generated
- **Top Earning Products**: Identifies products with highest revenue generation

### Data Processing
- CSV data loading and parsing
- Date conversion and monthly grouping
- Revenue calculations (quantity × price)
- Statistical aggregations

### Visualizations
- Monthly sales charts
- Top 5 products by revenue charts

## Technologies Used

- **Python**: Core programming language
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Data visualization
- **DateUtil**: Date parsing utilities

## File Structure

```
├── parse.py              # Main analysis script
├── sales_dataset.csv     # Sales data file
├── README.md            # Project documentation
└── venv/                # Python virtual environment
```

## Usage

1. Ensure you have Python installed
2. Activate the virtual environment:
   ```bash
   venv\Scripts\activate
   ```
3. Run the analysis:
   ```bash
   python parse.py
   ```

## Sample Output

The script provides:
- Monthly sales totals with quantities and revenue
- Product performance rankings
- Top earning products sorted by revenue

## Data Format

The CSV file contains columns:
- **Date**: Transaction date
- **Product**: Product name
- **Quantity**: Number of units sold
- **Price**: Price per unit

## Course Context

This project demonstrates practical application of Python for data analysis, including:
- Data manipulation with pandas
- Statistical analysis and aggregations
- Data visualization
- Working with time series data
- CSV file processing

Developed as part of the Santander "Python and Cursor: Smarter development with AI" course.
