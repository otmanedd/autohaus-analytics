# simple_etl_sqlite.py
# ETL Script für Mac + SQLite

import pandas as pd
from sqlalchemy import create_engine, text

# Datenbank-Verbindung (SQLite lokal)
engine = create_engine("sqlite:///autohaus.db")

# Tabellen erstellen (einzeln, kompatibel mit SQLite)
ddl_statements = [
    """
    CREATE TABLE IF NOT EXISTS dim_customer (
        customer_id INTEGER PRIMARY KEY,
        name TEXT,
        email TEXT,
        city TEXT,
        signup_date DATE
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS dim_vehicle (
        vehicle_id INTEGER PRIMARY KEY,
        model TEXT,
        brand TEXT,
        category TEXT
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS dim_date (
        date_id DATE PRIMARY KEY,
        year INT, month INT, day INT, quarter INT, weekday INT
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS fact_sales (
        sale_id INTEGER PRIMARY KEY,
        sale_date DATE,
        customer_id INTEGER,
        vehicle_id INTEGER,
        price NUMERIC
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS fact_service (
        service_id INTEGER PRIMARY KEY,
        service_date DATE,
        customer_id INTEGER,
        service_type TEXT,
        cost NUMERIC
    );
    """
]

with engine.begin() as conn:
    for ddl in ddl_statements:
        conn.execute(text(ddl))

print("Alle Tabellen erfolgreich in SQLite erstellt ✅")

# CSV-Dateien laden
df_customers = pd.read_csv('data/customers.csv', parse_dates=['signup_date'])
df_sales = pd.read_csv('data/sales.csv', parse_dates=['sale_date'])
df_vehicles = pd.read_csv('data/vehicles.csv')
df_service = pd.read_csv('data/service.csv', parse_dates=['service_date'])

# Transform: E-Mail kleinschreiben, fehlende Werte auffüllen
df_customers['email'] = df_customers['email'].str.lower().fillna('unknown@example.com')

# Datumstabelle erstellen
dates = pd.DataFrame({'date_id': pd.to_datetime(df_sales['sale_date'].unique())})
dates['year'] = dates['date_id'].dt.year
dates['month'] = dates['date_id'].dt.month
dates['day'] = dates['date_id'].dt.day
dates['quarter'] = dates['date_id'].dt.quarter
dates['weekday'] = dates['date_id'].dt.weekday

# vehicle_id in sales mappen
vehicle_map = dict(zip(df_vehicles['model'], df_vehicles['vehicle_id']))
df_sales['vehicle_id'] = df_sales['vehicle_model'].map(vehicle_map).fillna(0).astype(int)

# Daten in SQLite laden
df_customers.to_sql('dim_customer', engine, if_exists='replace', index=False)
df_vehicles.to_sql('dim_vehicle', engine, if_exists='replace', index=False)
dates.to_sql('dim_date', engine, if_exists='replace', index=False)
df_sales[['sale_id','sale_date','customer_id','vehicle_id','price']].to_sql('fact_sales', engine, if_exists='replace', index=False)
df_service[['service_id','service_date','customer_id','service_type','cost']].to_sql('fact_service', engine, if_exists='replace', index=False)

print('ETL erfolgreich abgeschlossen ✅')

