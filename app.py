from pathlib import Path

from flask import Flask, jsonify, request

from jobfeed.feed import load, search

app = Flask(__name__)
DATA = Path(__file__).parent / "data" / "jobs.json"

@app.get("/jobs")
def jobs():
    results = search(load(DATA),
                     city=request.args.get("city"),
                     role_contains=request.args.get("q"))
    return jsonify(results)

if __name__ == "__main__":
    app.run(port=5001)