from sqlalchemy import create_engine
import pandas as pd

# Example: your cleaned dataframe
# df = your cleaned dataframe

# PostgreSQL connection details
username = "postgres"       # your PostgreSQL username
password = "123"            # your PostgreSQL password
host = "localhost"          # or your server's IP
port = "5433"               # your PostgreSQL port
database = "mydatabase"     # your database name

# Create SQLAlchemy engine
engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")

# Upload dataframe to PostgreSQL
# df.to_sql("cleaned_data", engine, if_exists="replace", index=False)

# print("✅ Data uploaded successfully to PostgreSQL!")