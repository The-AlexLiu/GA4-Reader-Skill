#!/usr/bin/env python3
import getpass
import json
import os
from pathlib import Path


CONFIG_FILE = Path("~/.workbuddy/secrets/ga4-reader.json").expanduser()


def main() -> None:
    api_url = input("GA4 Reader API URL: ").strip().rstrip("/")
    token = getpass.getpass("GA4 Reader Token: ").strip()
    if not api_url.startswith("https://") or len(token) < 32:
        raise SystemExit("Configuration is invalid; no file was written.")
    CONFIG_FILE.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    CONFIG_FILE.write_text(
        json.dumps({"api_url": api_url, "token": token}), encoding="utf-8"
    )
    os.chmod(CONFIG_FILE, 0o600)
    print(f"Configured {CONFIG_FILE}. The token was not displayed.")


if __name__ == "__main__":
    main()
