import pandas as pd
from sqlalchemy import create_engine

# Load your CSV
df = pd.read_csv('food_delivery_orders.csv')

# Connect to PostgreSQL
engine = create_engine('postgresql://postgres:2133@localhost:5432/mydatabase')

# Insert data
df.to_sql('delivery_orders', engine, index=False, if_exists='replace')

print("✅ Data inserted successfully!")