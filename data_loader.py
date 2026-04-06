import pandas as pd

def load_data(file_path):
    df = pd.read_csv(file_path)

    required_columns = ['order_id', 'date', 'product', 'quantity', 'price', 'region']

    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Нет колонки: {col}")

    df['quantity'] = pd.to_numeric(df['quantity'], errors='raise')
    df['price'] = pd.to_numeric(df['price'], errors='raise')
    df['date'] = pd.to_datetime(df['date'], errors='raise')

    if (df['quantity'] <= 0).any():
        raise ValueError("Количество должно быть > 0")

    if (df['price'] <= 0).any():
        raise ValueError("Цена должна быть > 0")

    df['total'] = df['quantity'] * df['price']

    return df