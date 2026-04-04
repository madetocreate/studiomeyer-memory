"""
StudioMeyer Memory \u2014 Import ChatGPT History Example

Import your ChatGPT conversations into StudioMeyer Memory.
Extracts learnings, entities, decisions, and relations.

Step 1: Export from ChatGPT (Settings \u2192 Data Controls \u2192 Export Data)
Step 2: Run this script with the downloaded JSON file

Requirements:
  pip install requests

Docs: https://memory.studiomeyer.io
"""

import json
import os
import sys
import requests

API_URL = os.getenv("NEX_API_URL", "https://memory.studiomeyer.io")
API_KEY = os.getenv("NEX_API_KEY", "nex_your_key_here")  # Set via: export NEX_API_KEY=nex_...

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


def import_chatgpt(file_path: str, dry_run: bool = True):
    """Import ChatGPT export file into StudioMeyer Memory."""
    print(f"Reading {file_path}...")

    with open(file_path, "r", encoding="utf-8") as f:
        data = f.read()

    print("Analyzing export...")
    resp = requests.post(f"{API_URL}/api/import", headers=headers, json={
        "data": data,
        "action": "analyze",
        "platform": "chatgpt",
    })

    analysis = resp.json()
    stats = analysis.get("stats", {})
    print(f"  Platform: {analysis.get('platform', 'unknown')}")
    print(f"  Conversations: {stats.get('conversations', 0)}")
    print(f"  Learnings to extract: {stats.get('learnings', 0)}")
    print(f"  Entities to extract: {stats.get('entities', 0)}")
    print(f"  Decisions to extract: {stats.get('decisions', 0)}")

    if dry_run:
        print("\n[DRY RUN] No data imported. Run with --import to import.")
        return

    print("\nImporting...")
    resp = requests.post(f"{API_URL}/api/import", headers=headers, json={
        "data": data,
        "action": "import",
        "platform": "chatgpt",
    })

    result = resp.json()
    print(f"  Success: {result.get('success', False)}")
    print(f"  Message: {result.get('message', '')}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python import-chatgpt.py conversations.json          # Analyze only")
        print("  python import-chatgpt.py conversations.json --import  # Import")
        sys.exit(1)

    file_path = sys.argv[1]
    do_import = "--import" in sys.argv

    import_chatgpt(file_path, dry_run=not do_import)
