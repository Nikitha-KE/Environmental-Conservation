from prophet import Prophet

def forecast(df):
    data = df[["timestamp","energy_consumption"]]
    data.columns = ["ds","y"]

    model = Prophet()
    model.fit(data)

    future = model.make_future_dataframe(periods=48,freq="H")
    forecast = model.predict(future)

    return forecast
