import pandas as pd

def load_data():
    # Load datasets
    A = pd.read_csv("data/db_building_A.csv")
    B = pd.read_csv("data/db_building_B.csv")

    # Merge
    df = pd.concat([A, B])

    # Automatically detect first column as timestamp
    time_col = df.columns[0]

    df[time_col] = pd.to_datetime(df[time_col])

    # Fill missing values
    df = df.fillna(method="ffill")

    # Feature engineering
    df["hour"] = df[time_col].dt.hour
    df["day"] = df[time_col].dt.dayofweek
    df["month"] = df[time_col].dt.month
    df["weekend"] = df["day"].isin([5,6]).astype(int)

    # Rename to standard name
    df.rename(columns={time_col: "timestamp"}, inplace=True)

    return df

