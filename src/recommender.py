import pandas as pd
import joblib

df = pd.read_csv("data/processed.csv")

knn = joblib.load("models/knn_model.pkl")
scaler = joblib.load("models/scaler.pkl")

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

def recommend(song_name):

    result = df[df["track_name"].str.lower() == song_name.lower()]

    if result.empty:
        return []

    index = result.index[0]

    song_features = scaler.transform(df.loc[[index], features])

    distances, indices = knn.kneighbors(song_features)

    recommendations = []

    for i in indices[0][1:]:

        recommendations.append({
            "Song": df.iloc[i]["track_name"],
            "Artist": df.iloc[i]["track_artist"],
            "Genre": df.iloc[i]["playlist_genre"]
        })

    return recommendations