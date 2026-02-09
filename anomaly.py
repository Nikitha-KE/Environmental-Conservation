from sklearn.ensemble import IsolationForest

def detect(df):
    # Find numeric energy column automatically
    energy_col = df.select_dtypes(include=['number']).columns[0]

    model = IsolationForest(contamination=0.05)
    df["anomaly"] = model.fit_predict(df[[energy_col]])

    # Rename energy column to standard name
    df.rename(columns={energy_col: "energy_consumption"}, inplace=True)

    return df
