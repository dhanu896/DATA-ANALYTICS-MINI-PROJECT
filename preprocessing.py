# =========================
# preprocessing.py
# =========================
import pandas as pd

def preprocess_data(df):
    df = df.copy()

    # Remove missing values
    df.dropna(inplace=True)

    # Create TransactionID (since dataset doesn't have it)
    df['TransactionID'] = df.index

    return df


def create_basket(df):
    # Create basket format
    basket = df.groupby(['TransactionID', 'ProductID'])['Quantity'] \
               .sum().unstack().fillna(0)

    # Convert to binary (1 = purchased, 0 = not purchased)
    basket = (basket > 0).astype(int)
    return basket