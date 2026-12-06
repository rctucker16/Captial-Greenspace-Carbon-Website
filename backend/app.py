import os
from flask import Flask, jsonify, send_from_directory
import db_queries

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "frontend"))
DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "data"))

app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


@app.route("/")
def serve_index():
    """Serves index.html from the frontend folder."""
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/data/<path:filename>")
def serve_data(filename):
    """Serves local data files such as GeoTIFF rasters."""
    return send_from_directory(DATA_DIR, filename)


@app.route("/api/carbon-quartiles")
def api_carbon_quartiles():
    """Returns carbon quartile and metric rows from Oracle as a GeoJSON FeatureCollection."""
    rows = db_queries.fetch_greenspace_carbon_metrics(include_geom=True)
    return jsonify(db_queries.build_carbon_geojson(rows))


@app.route("/api/ed-quartiles")
def api_ed_quartiles():
    """Returns environmental deprivation rows from Oracle as a GeoJSON FeatureCollection."""
    rows = db_queries.fetch_environmental_deprivation(include_geom=True)
    return jsonify(db_queries.build_deprivation_geojson(rows))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
