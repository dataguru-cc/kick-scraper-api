"""Kick scraper API: DataGuru Python SDK example.

Runs DataGuru's Kick APIs and prints the JSON they return:
  - Kick Category Directory: $0.0012 per successful request ($1.20 per 1,000)
  - Kick Stream Details: $0.0022 per successful request ($2.20 per 1,000)
  - Kick Streamer Profile: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py kick-category
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def kick_category(dg):
    """Kick Category Directory: Scrape top live channels, viewer counts, and tags for a specific category on Kick."""
    return dg.call(
        "kick-category",
        category_slug="grand-theft-auto-v",
    )


def kick_stream(dg):
    """Kick Stream Details: Scrape live stream status, current viewer count, stream title, category, and playback details on Kick."""
    return dg.call("kick-stream")


def kick_profile(dg):
    """Kick Streamer Profile: Scrape Kick streamer profile including bio, follower count, verified badge, avatar, and social links."""
    return dg.call(
        "kick-profile",
        username="xqc",
    )


EXAMPLES = {
    "kick-category": kick_category,
    "kick-stream": kick_stream,
    "kick-profile": kick_profile,
}
DEFAULT = ['kick-category', 'kick-stream', 'kick-profile']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
