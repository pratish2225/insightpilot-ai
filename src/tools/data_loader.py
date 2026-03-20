import pandas as pd

DATA_PATH = "data/ecommerce_sales.csv"


def load_dataset():
    """
    Load the ecommerce dataset
    """
    df = pd.read_csv(DATA_PATH)
    return df


def dataset_info():
    """
    Return dataset shape and column names
    """
    df = load_dataset()

    info = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": list(df.columns)
    }

    return info


def preview_dataset():
    """
    Return first 5 rows
    """
    df = load_dataset()
    return df.head()