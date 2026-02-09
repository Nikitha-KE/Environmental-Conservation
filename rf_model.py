from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler

def train_rf(df):
    features = ["temperature","humidity","hour","day","month","weekend"]
    X = df[features]
    y = df["energy_consumption"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = RandomForestRegressor()
    model.fit(X_scaled, y)

    return model
