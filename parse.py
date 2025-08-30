"""
Suppose we have a CSV file with sales data from a shop, with columns such as "date", "product", "quantity sold", "price". The objective is to analyse this data to obtain:

Total sales per month.
Best-selling product (in quantity) and product with the highest revenue.
Visualisations: sales chart by month, sales chart by product (top 5).
We will use pandas for data manipulation and matplotlib (or seaborn) for graphing. This exercise reflects common data analytics tasks.
"""

import pandas as pd


# define the columns of the csv file
columns = ["date", "product", "quantity", "price"]
file_path = "sales_dataset.csv"

def load_data(file_path, columns):
    """
    Load the CSV data into a pandas DataFrame.
    """
    return pd.read_csv(file_path)

# 1. Load CSV data
data = load_data(file_path, columns)

# 2. Calculate total sales per month
def calculate_total_sales_per_month(data):
    """
    Calculate the total sales per month.
    """
    # Create a copy to avoid modifying original data
    data_copy = data.copy()
    # Convert date column to datetime and extract month
    data_copy['Date'] = pd.to_datetime(data_copy['Date'])
    data_copy['month'] = data_copy['Date'].dt.to_period('M')
    return data_copy.groupby("month")[['Quantity', 'Price']].sum()

total_sales_per_month = calculate_total_sales_per_month(data)

print("total sales per month: ", total_sales_per_month)



# 3. Determine best-selling and highest revenue product

def calculate_best_selling_product(data):
    """
    Calculate the best-selling product.
    """
    return data.groupby("Product")[['Quantity', 'Price']].sum()

best_selling_product = calculate_best_selling_product(data)
print("best selling product: ", best_selling_product)

# 4. Calculate top earning products (by revenue)
def calculate_top_earning_products(data):
    """
    Calculate the top earning products by revenue.
    """
    # Calculate revenue for each row
    data_copy = data.copy()
    data_copy['revenue'] = data_copy['Quantity'] * data_copy['Price']
    # Group by product and sum revenue, then sort by revenue descending
    top_earners = data_copy.groupby("Product")['revenue'].sum().sort_values(ascending=False)
    return top_earners

top_earning_products = calculate_top_earning_products(data)
print("top earning products: ", top_earning_products)


# Charting sales by month
def chart_sales_by_month(data):
    """
    Chart the sales by month.
    """
    # Create a copy and prepare for monthly grouping
    data_copy = data.copy()
    data_copy['Date'] = pd.to_datetime(data_copy['Date'])
    data_copy['month'] = data_copy['Date'].dt.to_period('M')
    monthly_data = data_copy.groupby("month")[['Quantity', 'Price']].sum().reset_index()
    return monthly_data.plot(kind="bar", x="month", y="Quantity")

chart_sales_by_month(data)
# 5. Graph top 5 products by revenue

def graph_top_5_products_by_revenue(data):
    """
    Graph the top 5 products by revenue.
    """
    # Calculate revenue and get top 5 products
    data_copy = data.copy()
    data_copy['revenue'] = data_copy['Quantity'] * data_copy['Price']
    top_5_products = data_copy.groupby("Product")['revenue'].sum().nlargest(5).reset_index()
    return top_5_products.plot(kind="bar", x="Product", y="revenue")

graph_top_5_products_by_revenue(data)