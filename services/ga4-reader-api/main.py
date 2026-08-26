import hmac
import os
import re

import google.auth
from flask import Flask, jsonify, request
from google.auth.transport.requests import AuthorizedSession


ANALYTICS_SCOPE = "https://www.googleapis.com/auth/analytics.readonly"
DATA_API_BASE = "https://analyticsdata.googleapis.com/v1beta"
MAX_REQUEST_BYTES = 64 * 1024
MAX_ROWS = 10_000
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2}|today|yesterday|\d+daysAgo)$")


app = Flask(__name__)


def property_name() -> str:
    value = os.environ.get("GA4_PROPERTY_NAME", "").strip()
    if not re.match(r"^properties/\d+$", value):
        raise RuntimeError("GA4_PROPERTY_NAME must look like properties/123456789")
    return value


def error(message: str, status: int):
    return jsonify({"error": message}), status


def authorized() -> bool:
    expected = os.environ.get("GA4_READER_TOKEN", "")
    supplied = request.headers.get("X-GA4-READER-TOKEN", "")
    return bool(expected and supplied and hmac.compare_digest(expected, supplied))


def valid_date_ranges(date_ranges) -> bool:
    if not isinstance(date_ranges, list) or not 1 <= len(date_ranges) <= 4:
        return False
    return all(
        isinstance(item, dict)
        and DATE_RE.match(str(item.get("startDate", "")))
        and DATE_RE.match(str(item.get("endDate", "")))
        for item in date_ranges
    )


def sanitize_report(body: dict) -> dict:
    if not valid_date_ranges(body.get("dateRanges")):
        raise ValueError("dateRanges must contain 1-4 valid GA4 date ranges")

    sanitized = dict(body)
    sanitized.pop("property", None)
    try:
        limit = int(sanitized.get("limit", 1_000))
        offset = int(sanitized.get("offset", 0))
    except (TypeError, ValueError) as exc:
        raise ValueError("limit and offset must be integers") from exc

    if not 1 <= limit <= MAX_ROWS:
        raise ValueError(f"limit must be between 1 and {MAX_ROWS}")
    if offset < 0:
        raise ValueError("offset must be zero or greater")

    sanitized["limit"] = str(limit)
    sanitized["offset"] = str(offset)
    sanitized["returnPropertyQuota"] = True
    return sanitized


def analytics_session() -> AuthorizedSession:
    credentials, _ = google.auth.default(scopes=[ANALYTICS_SCOPE])
    return AuthorizedSession(credentials)


@app.get("/health")
def health():
    try:
        configured_property = property_name()
    except RuntimeError as exc:
        return error(str(exc), 503)
    return jsonify(
        {
            "status": "ok",
            "service": "ga4-reader",
            "version": "1.0.0",
            "property": configured_property,
            "timezone": os.environ.get("GA4_TIMEZONE", "UTC"),
            "currency": os.environ.get("GA4_CURRENCY", "USD"),
        }
    )


@app.post("/v1/report")
def report():
    if not authorized():
        return error("unauthorized", 401)
    if request.content_length and request.content_length > MAX_REQUEST_BYTES:
        return error("request body is too large", 413)

    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return error("request body must be a JSON object", 400)

    try:
        configured_property = property_name()
        payload = sanitize_report(body)
        response = analytics_session().post(
            f"{DATA_API_BASE}/{configured_property}:runReport",
            json=payload,
            timeout=60,
        )
    except ValueError as exc:
        return error(str(exc), 400)
    except Exception:
        app.logger.exception("GA4 request failed")
        return error("GA4 request failed", 502)

    result = response.json() if response.content else {}
    return jsonify(result), response.status_code


@app.get("/v1/metadata")
def metadata():
    if not authorized():
        return error("unauthorized", 401)
    try:
        configured_property = property_name()
        response = analytics_session().get(
            f"{DATA_API_BASE}/{configured_property}/metadata",
            timeout=60,
        )
    except Exception:
        app.logger.exception("GA4 metadata request failed")
        return error("GA4 metadata request failed", 502)

    result = response.json() if response.content else {}
    return jsonify(result), response.status_code


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
