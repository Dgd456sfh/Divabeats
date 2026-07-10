import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import NearestNeighbors

# Load dataset
df = pd.read_csv("data/spotify.csv")

# Remove duplicates and null values
df = df.drop_duplicates()
df = df.dropna()

# Features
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

# Scale data
scaler = StandardScaler()
X = scaler.fit_transform(df[features])

# Train KNN
knn = NearestNeighbors(
    n_neighbors=11,
    metric="cosine"
)

knn.fit(X)

# Save everything
joblib.dump(knn, "models/knn_model.pkl")
joblib.dump(scaler, "models/scaler.pkl")
df.to_csv("data/processed.csv", index=False)

print("✅ KNN Model Saved Successfully!")