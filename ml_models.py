from sklearn.ensemble import RandomForestRegressor, IsolationForest
from prophet import Prophet
from src.data_cleaning import clean_data

def train_models():

    df = clean_data()

    X = df[["hour","day","month","weekend"]]
    y = df["energy"]

    # Random Forest
    rf = RandomForestRegressor()
    rf.fit(X, y)

    # Isolation Forest
    iso = IsolationForest(contamination=0.05)
    df["anomaly"] = iso.fit_predict(y.values.reshape(-1,1))

    # Prophet Forecasting
    prophet_df = df[["timestamp","energy"]]
    prophet_df.columns = ["ds","y"]

    prophet = Prophet()
    prophet.fit(prophet_df)

    future = prophet.make_future_dataframe(periods=24, freq="H")
    forecast = prophet.predict(future)

    return rf, iso, forecast, df["anomaly"].iloc[-1]
