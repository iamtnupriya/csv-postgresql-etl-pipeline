import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


import pandas as pd
from sqlalchemy import create_engine
from config.db_config import DATABASE_URL

# Extract
df = pd.read_csv("data/employees.csv")

print("Data extracted successfully")

# Transform
df['age'] = df['age'].fillna(df['age'].mean())
df['salary'] = df['salary'].fillna(0)

df = df.drop_duplicates()

df['age'] = df['age'].astype(int)
df['salary'] = df['salary'].astype(int)

print("Data transformed successfully")

# Load
engine = create_engine(DATABASE_URL)

df.to_sql("employees", engine, if_exists="replace", index=False)

print("Data loaded into PostgreSQL successfully")