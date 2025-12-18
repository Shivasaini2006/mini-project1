import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

# Number of records
n = 1000

# Define categories
branches = ['A', 'B', 'C']
cities = {'A': 'Yangon', 'B': 'Mandalay', 'C': 'Naypyitaw'}
product_lines = ['Health and beauty', 'Electronic accessories', 'Home and lifestyle', 
                 'Sports and travel', 'Food and beverages', 'Fashion accessories']
customer_types = ['Member', 'Normal']
genders = ['Male', 'Female']
payment_methods = ['Ewallet', 'Cash', 'Credit card']

# Generate data
data = {
    'Invoice ID': [f'{np.random.randint(100,999)}-{np.random.randint(10,99)}-{np.random.randint(1000,9999)}' 
                   for _ in range(n)],
    'Branch': np.random.choice(branches, n),
    'Customer type': np.random.choice(customer_types, n),
    'Gender': np.random.choice(genders, n),
    'Product line': np.random.choice(product_lines, n),
    'Unit price': np.round(np.random.uniform(10, 100, n), 2),
    'Quantity': np.random.randint(1, 11, n)
}

# Add city based on branch
data['City'] = [cities[b] for b in data['Branch']]

# Generate dates between Jan 1 - Mar 31, 2019
start_date = datetime(2019, 1, 1)
data['Date'] = [(start_date + timedelta(days=np.random.randint(0, 90))).strftime('%m/%d/%Y') 
                for _ in range(n)]

# Generate times
data['Time'] = [f'{np.random.randint(10,21)}:{np.random.randint(0,60):02d}' for _ in range(n)]

# Calculate financial columns
data['cogs'] = np.round(data['Unit price'] * data['Quantity'], 2)
data['Tax 5%'] = np.round(data['cogs'] * 0.05, 4)
data['Total'] = np.round(data['cogs'] + data['Tax 5%'], 4)
data['Payment'] = np.random.choice(payment_methods, n)
data['gross margin percentage'] = 4.761904762
data['gross income'] = data['Tax 5%']
data['Rating'] = np.round(np.random.uniform(4, 10, n), 1)

# Create DataFrame with proper column order
df = pd.DataFrame(data)
df = df[['Invoice ID', 'Branch', 'City', 'Customer type', 'Gender', 'Product line', 
         'Unit price', 'Quantity', 'Tax 5%', 'Total', 'Date', 'Time', 'Payment', 
         'cogs', 'gross margin percentage', 'gross income', 'Rating']]

# Save to CSV
df.to_csv('C:/Users/user/Supermarket_Sales_Analysis/data/supermarket_sales.csv', index=False)

print(f'✓ Dataset created successfully!')
print(f'  • Total rows: {len(df):,}')
print(f'  • Total columns: {len(df.columns)}')
print(f'\nFirst few rows:')
print(df.head())
