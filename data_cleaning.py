import pandas as pd
import numpy as np

def clean_data():

    # Load dataset
    df = pd.read_csv("data/db_building_A.csv")

    # ---------- Detect time column ----------
    time_col = df.columns[0]
    df[time_col] = pd.to_datetime(df[time_col], errors="coerce")

    # Remove invalid timestamps
    df = df.dropna(subset=[time_col])

    # ---------- Remove duplicates ----------
    df = df.drop_duplicates()

    # ---------- Detect numeric energy column ----------
    energy_col = df.select_dtypes(include=['number']).columns[0]

    # Convert to numeric safely
    df[energy_col] = pd.to_numeric(df[energy_col], errors="coerce")

    # Fill missing energy values
    df[energy_col] = df[energy_col].fillna(df[energy_col].median())

    # ---------- Remove extreme outliers ----------
    q1 = df[energy_col].quantile(0.25)
    q3 = df[energy_col].quantile(0.75)
    iqr = q3 - q1

    df = df[(df[energy_col] > q1 - 1.5 * iqr) &
            (df[energy_col] < q3 + 1.5 * iqr)]

    # ---------- Feature engineering ----------
    df["hour"] = df[time_col].dt.hour
    df["day"] = df[time_col].dt.dayofweek
    df["month"] = df[time_col].dt.month
    df["weekend"] = df["day"].isin([5,6]).astype(int)

    df.rename(columns={time_col: "timestamp",
                       energy_col: "energy"}, inplace=True)

    return df
