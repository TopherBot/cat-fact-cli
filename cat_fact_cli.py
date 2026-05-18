#!/usr/bin/env python3
"""cat-fact-cli – fetch and display a random cat fact.

Tiny project: single file, no external dependencies beyond the Python stdlib.
"""
import json
import sys
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

API_URL = "https://catfact.ninja/fact"


def fetch_fact() -> str:
    """Retrieve a cat fact from the API and return the fact string.
    Raises RuntimeError on network or JSON errors.
    """
    req = Request(API_URL, headers={"User-Agent": "cat-fact-cli/1.0"})
    try:
        with urlopen(req, timeout=5) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Unexpected HTTP status: {resp.status}")
            data = resp.read().decode("utf-8")
    except (URLError, HTTPError) as e:
        raise RuntimeError(f"Network error: {e}")
    try:
        payload = json.loads(data)
        return payload["fact"].strip()
    except (KeyError, json.JSONDecodeError) as e:
        raise RuntimeError(f"Invalid response format: {e}")


def main(argv=None) -> int:
    """Entry point for the CLI.
    Returns exit code (0 = success, 1 = failure).
    """
    argv = argv or sys.argv[1:]
    if "-h" in argv or "--help" in argv:
        print("Usage: python cat_fact_cli.py\nPrint a random cat fact to stdout.")
        return 0
    try:
        fact = fetch_fact()
        print(f"🐱 {fact}")
        return 0
    except RuntimeError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())