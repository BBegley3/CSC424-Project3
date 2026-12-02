import os
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv
from flask import Flask, render_template

load_dotenv()

DOTNET_API_URL = os.environ.get("DOTNET_API_URL", "http://dotnet-api:8080")
GO_API_URL = os.environ.get("GO_API_URL", "http://go-api:9090")

app = Flask(__name__)


def fetch_json(url, timeout=3):
    try:
        resp = requests.get(url, timeout=timeout)
        resp.raise_for_status()
        return resp.json(), None
    except requests.exceptions.RequestException as exc:
        return None, str(exc)


@app.route("/")
def index():
    dotnet_data, dotnet_error = fetch_json(f"{DOTNET_API_URL}/api/status")
    go_data, go_error = fetch_json(f"{GO_API_URL}/api/health")

    return render_template(
        "index.html",
        dotnet_data=dotnet_data,
        dotnet_error=dotnet_error,
        dotnet_url=DOTNET_API_URL,
        go_data=go_data,
        go_error=go_error,
        go_url=GO_API_URL,
        now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    )


@app.route("/healthz")
def healthz():
    return {"service": "frontend", "status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
