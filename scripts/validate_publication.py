#!/usr/bin/env python3
"""Validate counts and reject sensitive or malformed publication content."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "README.md", "METHODS.md", "LIMITATIONS.md", "CORRECTIONS.md", "REPRODUCTION.md",
    "PROVENANCE.md", "AI_USE.md", "SECURITY.md", "LICENSE", "DATA_LICENSE.md", "CITATION.cff",
}
TEXT_SUFFIXES = {".cff", ".csv", ".json", ".jsonl", ".md", ".py", ".toml", ".yml"}
SENSITIVE_PATTERNS = {
    "absolute user path": re.compile(r"(?:/" + r"Users/|/" + r"home/|[A-Za-z]:\\\\Users\\\\)"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "common secret token": re.compile(r"(?:sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"),
}
PRIVATE_MARKERS = ("visitor_id", "client_id", "user_agent", "ip_address", "raw_export")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    failures: list[str] = []
    files = [path for path in ROOT.rglob("*") if path.is_file() and ".git" not in path.parts]
    names = {path.relative_to(ROOT).as_posix() for path in files}
    failures.extend(f"missing required file: {name}" for name in sorted(REQUIRED - names))

    for path in files:
        if path.is_symlink():
            failures.append(f"symlink not allowed: {path.relative_to(ROOT)}")
        if path.stat().st_size > 2_000_000:
            failures.append(f"file exceeds 2 MB: {path.relative_to(ROOT)}")
        if path.suffix not in TEXT_SUFFIXES and path.name != "LICENSE":
            continue
        text = path.read_text(encoding="utf-8")
        for label, pattern in SENSITIVE_PATTERNS.items():
            if pattern.search(text):
                failures.append(f"{label} in {path.relative_to(ROOT)}")

    for folder in ("data", "src", "tests"):
        for path in (ROOT / folder).rglob("*"):
            if not path.is_file():
                continue
            lowered = path.read_text(encoding="utf-8").lower()
            for marker in PRIVATE_MARKERS:
                if marker in lowered:
                    failures.append(f"private-data field {marker!r} in {path.relative_to(ROOT)}")

    manifest = json.loads((ROOT / "data" / "study_manifest.json").read_text())
    locked = manifest["locked_observations"]
    if locked["ga4_llm_referrals"]["sessions"] != 13 or locked["ga4_llm_referrals"]["users"] != 12:
        failures.append("GA4 locked counts drifted")
    if locked["custom_referrer_event"] != {"events": 29, "users": 27}:
        failures.append("custom-event locked counts drifted")
    if locked["perplexity_citation_audit"] != {
        "queries": 10, "product_mentions": 1, "generic_queries": 9, "generic_product_mentions": 0
    }:
        failures.append("Perplexity audit counts drifted")
    if locked["web_search_audit"] != {"queries": 10, "site_appearances": 3}:
        failures.append("web-search audit counts drifted")

    sources = read_csv(ROOT / "data" / "source_sessions.csv")
    landings = read_csv(ROOT / "data" / "landing_pages.csv")
    if {row["source"]: int(row["sessions"]) for row in sources} != {
        "ChatGPT": 10, "Perplexity": 2, "Claude": 1
    }:
        failures.append("source session distribution drifted")
    if {row["landing_page_group"]: int(row["sessions"]) for row in landings} != {
        "comparison": 8, "homepage": 3, "other": 2
    }:
        failures.append("landing-page session distribution drifted")

    aggregate_hashes = {
        "observations.csv": "1f2ecf0dfab06beb8e9bee4939a19a3bb6a90a1b7115ff2834eb9157221f268e",
        "source_sessions.csv": "6440d0c61ce7683b44700470d1eddaa74901bbc0ec8e85ad1bb0daf15a4ad911",
        "landing_pages.csv": "c7300d40244bc47046ce962e0b167055e834ab3ccd6ab1bd21d47480c71e6368",
        "engagement_snapshot.csv": "c5e9f0d09cd8cb076a63ecdc97c49761c22d920045905270ff9b8d2bfec10719",
    }
    for name, expected_hash in aggregate_hashes.items():
        digest = hashlib.sha256((ROOT / "data" / name).read_bytes()).hexdigest()
        if digest != expected_hash:
            failures.append(f"published aggregate values drifted in {name}")

    panel = json.loads((ROOT / "data" / "synthetic_query_panel.json").read_text())
    if len(panel) != 10 or len({row["id"] for row in panel}) != 10:
        failures.append("synthetic query count or uniqueness drifted")
    if any(row.get("synthetic") is not True for row in panel):
        failures.append("every public query template must be explicitly synthetic")
    if Counter(row["category"] for row in panel) != Counter({
        "category": 2, "alternative": 3, "feature": 3,
        "pain_point": 1, "branded_control": 1,
    }):
        failures.append("synthetic query category distribution drifted")

    if failures:
        print("Publication validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print(f"Publication validation passed: {len(files)} files, 10 synthetic query templates, 4 measurement series.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
