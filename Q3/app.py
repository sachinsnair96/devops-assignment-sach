#!/usr/bin/env python3
# Very small Flask app to return the JSON saved from config_parser.py

from flask import Flask, jsonify, abort
import json
from pathlib import Path

app = Flask(__name__)
DATA_FILE = Path("Q3/database.json")

@app.route("/config", methods=["GET"])
def get_config():
    if not DATA_FILE.exists():
        abort(404, "Data not found. Run config_parser.py first.")
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
