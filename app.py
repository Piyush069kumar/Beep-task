import os
from pathlib import Path

from flask import Flask, jsonify, request, send_file

from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "jobs.json"
INDEX_PATH = BASE_DIR / "index.html"

app = Flask(__name__)
app.json.sort_keys = False


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@app.get("/")
def root():
    if INDEX_PATH.exists():
        return send_file(INDEX_PATH)
    return jsonify({"status": "ok", "endpoint": "/jobs"})


@app.get("/jobs")
def get_jobs():
    city = request.args.get("city")
    q = request.args.get("q")
    fresher_param = request.args.get("fresher_only", "true").strip().lower()
    fresher_only = fresher_param not in {"false", "0", "no"}
    jobs = load(DATA_PATH)
    return jsonify(search(jobs, city=city, role_contains=q, fresher_only=fresher_only))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    on_render = "PORT" in os.environ
    app.run(
        host="0.0.0.0" if on_render else "127.0.0.1",
        port=port,
        debug=not on_render,
    )
