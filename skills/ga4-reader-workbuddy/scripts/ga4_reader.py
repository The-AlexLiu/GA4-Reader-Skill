#!/usr/bin/env python3
import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path


CONFIG_FILE = Path("~/.workbuddy/secrets/ga4-reader.json").expanduser()


def load_config() -> dict:
    if not CONFIG_FILE.is_file():
        raise RuntimeError("GA4 Reader is not configured. Read references/first-use.md.")
    config = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    if not config.get("api_url") or not config.get("token"):
        raise RuntimeError("GA4 Reader configuration is incomplete.")
    return config


def call(url: str, method: str, token: str | None = None, body=None):
    headers = {"Accept": "application/json"}
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode("utf-8")
    if token:
        headers["X-GA4-READER-TOKEN"] = token
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        message = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Reader API returned HTTP {exc.code}: {message}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Cannot reach Reader API: {exc.reason}") from exc


def main() -> int:
    parser = argparse.ArgumentParser(description="Query a GA4 Reader API")
    parser.add_argument("--health", action="store_true")
    parser.add_argument("--request", help="Path to a GA4 runReport JSON body")
    args = parser.parse_args()
    try:
        config = load_config()
        base_url = config["api_url"].rstrip("/")
        if args.health:
            result = call(f"{base_url}/health", "GET")
        else:
            if not args.request:
                raise RuntimeError("Provide --request FILE.")
            body = json.loads(Path(args.request).read_text(encoding="utf-8"))
            result = call(f"{base_url}/v1/report", "POST", config["token"], body)
    except (RuntimeError, OSError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
