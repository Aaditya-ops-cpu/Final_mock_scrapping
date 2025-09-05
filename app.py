# app.py
from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from bson import ObjectId
import re
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

API_KEY = "my_secret_api_key"

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["tenders_db"]
collection = db["tenders"]

def check_api_key():
    key = request.headers.get("X-API-Key")
    return key == API_KEY

def serialize_tender(tender):
    tender["_id"] = str(tender["_id"])
    return tender

@app.route("/")
def home():
    return render_template("index.html")

# Helper: convert a keyword input (string or list) into a clean token list
def extract_tokens(raw):
    tokens = []
    if raw is None:
        return tokens
    # If it's a single string (e.g., "solar, metro"), convert to list first
    if isinstance(raw, str):
        parts = re.split(r'[,\n]+', raw)   # split on commas/newlines then further split below
    elif isinstance(raw, list):
        parts = raw
    else:
        # fallback - stringify
        parts = [str(raw)]
    for p in parts:
        # split each part on whitespace and commas to be robust
        for tok in re.split(r'[\s,]+', p):
            t = tok.strip()
            if t:
                tokens.append(t)
    return tokens

# GET /v1/tenders supports keywords in query param (keywords=solar or keywords=solar,metro)
@app.route("/v1/tenders", methods=["GET"])
def get_tenders():
    if not check_api_key():
        return jsonify({"status": "error", "message": "Invalid API Key"}), 401

    country = request.args.get("country")
    state = request.args.get("state")
    keywords_raw = request.args.get("keywords")  # may be None or a comma/space separated string
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    query = {}
    if country:
        query["country"] = country
    if state:
        query["state"] = state

    keywords = extract_tokens(keywords_raw)
    if keywords:
        or_conditions = []
        for kw in keywords:
            pat = re.escape(kw)
            regex = {"$regex": pat, "$options": "i"}
            or_conditions.append({"tenderDetails.title": regex})
            or_conditions.append({"tenderDetails.procurementSummary": regex})
        query["$or"] = or_conditions

    app.logger.info(f"[GET] Built query: {query}")

    total_results = collection.count_documents(query)
    total_pages = max(1, -(-total_results // limit))
    cursor = collection.find(query).skip((page-1)*limit).limit(limit)

    data = [serialize_tender(t) for t in cursor]

    return jsonify({
        "status": "success",
        "results": len(data),
        "pagination": {
            "currentPage": page,
            "totalPages": total_pages,
            "totalResults": total_results,
            "limit": limit
        },
        "data": data
    })

# POST /v1/tenders/search
@app.route("/v1/tenders/search", methods=["POST"])
def search_tenders():
    if not check_api_key():
        return jsonify({"status": "error", "message": "Invalid API Key"}), 401

    body = request.json or {}
    app.logger.info(f"[POST] Request body: {body}")

    filters = body.get("filters", {})
    pagination = body.get("pagination", {})

    query = {}
    countries = filters.get("location", {}).get("country", [])
    states = filters.get("location", {}).get("state", [])
    keywords_raw = filters.get("keywords", {}).get("include", [])

    if countries:
        # ensure countries is a list
        if isinstance(countries, str):
            countries = [countries]
        query["country"] = {"$in": countries}
    if states:
        if isinstance(states, str):
            states = [states]
        query["state"] = {"$in": states}

    # robust keyword handling: accept list or string and split tokens
    keywords = extract_tokens(keywords_raw)
    if keywords:
        or_conditions = []
        for kw in keywords:
            pat = re.escape(kw)
            regex = {"$regex": pat, "$options": "i"}
            or_conditions.append({"tenderDetails.title": regex})
            or_conditions.append({"tenderDetails.procurementSummary": regex})
            # optionally search referenceNumber and sourceUrl too:
            or_conditions.append({"tenderDetails.referenceNumber": regex})
            or_conditions.append({"sourceUrl": regex})
        query["$or"] = or_conditions

    page = pagination.get("page", 1)
    limit = pagination.get("limit", 10)

    app.logger.info(f"[POST] Built query: {query}")

    total_results = collection.count_documents(query)
    total_pages = max(1, -(-total_results // limit))
    cursor = collection.find(query).skip((page-1)*limit).limit(limit)

    data = [serialize_tender(t) for t in cursor]

    return jsonify({
        "status": "success",
        "results": len(data),
        "pagination": {
            "currentPage": page,
            "totalPages": total_pages,
            "totalResults": total_results,
            "limit": limit
        },
        "data": data
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
