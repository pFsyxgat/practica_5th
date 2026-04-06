import sqlite3
import pandas as pd

def save_to_db(df):
    conn = sqlite3.connect("sales.db")
    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()

def load_from_db():
    conn = sqlite3.connect("sales.db")
    df = pd.read_sql("SELECT * FROM sales", conn)
    conn.close()
    return df