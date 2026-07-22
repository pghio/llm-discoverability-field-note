from __future__ import annotations

import csv
import hashlib
import json
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from summarize import summarize  # noqa: E402


def read_csv(name: str) -> list[dict[str, str]]:
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


class PublicationContractTest(unittest.TestCase):
    def test_locked_counts(self) -> None:
        manifest = json.loads((ROOT / "data" / "study_manifest.json").read_text())
        locked = manifest["locked_observations"]
        self.assertEqual(locked["ga4_llm_referrals"], {
            "sessions": 13, "users": 12, "approximate_total_site_sessions": 2400
        })
        self.assertEqual(locked["custom_referrer_event"], {"events": 29, "users": 27})
        self.assertEqual(locked["perplexity_citation_audit"], {
            "queries": 10, "product_mentions": 1,
            "generic_queries": 9, "generic_product_mentions": 0,
        })
        self.assertEqual(locked["web_search_audit"], {"queries": 10, "site_appearances": 3})

    def test_same_unit_totals(self) -> None:
        sources = read_csv("source_sessions.csv")
        landings = read_csv("landing_pages.csv")
        self.assertEqual(
            {row["source"]: int(row["sessions"]) for row in sources},
            {"ChatGPT": 10, "Perplexity": 2, "Claude": 1},
        )
        self.assertEqual(
            {row["landing_page_group"]: int(row["sessions"]) for row in landings},
            {"comparison": 8, "homepage": 3, "other": 2},
        )

    def test_aggregate_files_are_locked(self) -> None:
        expected = {
            "observations.csv": "1f2ecf0dfab06beb8e9bee4939a19a3bb6a90a1b7115ff2834eb9157221f268e",
            "source_sessions.csv": "6440d0c61ce7683b44700470d1eddaa74901bbc0ec8e85ad1bb0daf15a4ad911",
            "landing_pages.csv": "c7300d40244bc47046ce962e0b167055e834ab3ccd6ab1bd21d47480c71e6368",
            "engagement_snapshot.csv": "c5e9f0d09cd8cb076a63ecdc97c49761c22d920045905270ff9b8d2bfec10719",
        }
        for name, digest in expected.items():
            self.assertEqual(hashlib.sha256((ROOT / "data" / name).read_bytes()).hexdigest(), digest)

    def test_synthetic_panel(self) -> None:
        panel = json.loads((ROOT / "data" / "synthetic_query_panel.json").read_text())
        self.assertEqual(len(panel), 10)
        self.assertEqual(len({row["id"] for row in panel}), 10)
        self.assertTrue(all(row["synthetic"] is True for row in panel))
        self.assertEqual(Counter(row["category"] for row in panel), {
            "category": 2, "alternative": 3, "feature": 3,
            "pain_point": 1, "branded_control": 1,
        })

    def test_summary_keeps_series_separate(self) -> None:
        result = summarize(ROOT / "data")
        self.assertEqual(result["measurement_series"]["ga4_llm_referrals"]["sessions"]["count"], 13)
        self.assertEqual(result["measurement_series"]["custom_referrer_event"]["events"]["count"], 29)
        serialized = json.dumps(result).lower()
        self.assertNotIn("attribution_gap", serialized)
        self.assertNotIn("capture_rate", serialized)
        self.assertNotIn("2.2", serialized)


if __name__ == "__main__":
    unittest.main()
