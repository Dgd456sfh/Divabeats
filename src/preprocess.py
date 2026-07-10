import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib

# Load dataset
df = pd.read_csv("data/spotify.csv")

# Remove duplicates
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

# Features for recommendation
features = [
    "danceability",
    "energy",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
    "track_popularity"
]

# Scale features
scaler = StandardScaler()
scaled_features = scaler.fit_transform(df[features])

# Save cleaned dataset
df.to_csv("data/processed.csv", index=False)

# Save scaler
joblib.dump(scaler, "models/scaler.pkl")

print("✅ Data preprocessing completed!")