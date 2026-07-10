import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask, jsonify
from flask_cors import CORS
from src.recommender import recommend
app = Flask(__name__)

CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "DivaBeats Flask API Running"
    })


@app.route("/recommend/<song>")
def get_recommendation(song):

    recommendations = recommend(song)

    return jsonify({
        "song": song,
        "recommendations": recommendations
    })


if __name__ == "__main__":
    app.run(debug=True)