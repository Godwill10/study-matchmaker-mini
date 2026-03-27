from flask import Flask, request, jsonify
from matcher import match_sessions, get_top_matches
from data import sessions

app = Flask(__name__)

@app.route("/")
def home():
    return "Study Matchmaker API is running!"

@app.route("/match", methods=["POST"])
def match():
    preferences = request.json
    matches = match_sessions(sessions, preferences)
    top_matches = get_top_matches(matches)
    return jsonify(top_matches)

if __name__ == "__main__":
    app.run(debug=True)
