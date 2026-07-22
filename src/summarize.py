#!/usr/bin/env python3
"""Summarize the sanitized field-note data without mixing measurement units."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def summarize(data_dir: Path) -> dict:
    observations = read_csv(data_dir / "observations.csv")
    by_series: dict[str, dict[str, dict[str, int | str]]] = {}
    for row in observations:
        by_series.setdefault(row["series"], {})[row["metric"]] = {
            "unit": row["unit"],
            "count": int(row["count"]),
        }

    sources = read_csv(data_dir / "source_sessions.csv")
    landings = read_csv(data_dir / "landing_pages.csv")
    engagement = read_csv(data_dir / "engagement_snapshot.csv")
    panel = json.loads((data_dir / "synthetic_query_panel.json").read_text(encoding="utf-8"))

    source_total = sum(int(row["sessions"]) for row in sources)
    landing_total = sum(int(row["sessions"]) for row in landings)

    return {
        "measurement_series": by_series,
        "ga4_source_distribution": {
            row["source"]: {
                "sessions": int(row["sessions"]),
                "share_of_ga4_llm_sessions": int(row["sessions"]) / source_total,
            }
            for row in sources
        },
        "ga4_landing_page_distribution": {
            row["landing_page_group"]: {
                "sessions": int(row["sessions"]),
                "share_of_ga4_llm_sessions": int(row["sessions"]) / landing_total,
            }
            for row in landings
        },
        "engagement_snapshot": [
            {
                "source": row["source"],
                "sample_sessions": int(row["sample_sessions"]),
                "average_engagement_seconds": int(row["average_engagement_seconds"]),
                "average_events_per_session": float(row["average_events_per_session"]),
                "interpretation": row["interpretation"],
            }
            for row in engagement
        ],
        "synthetic_query_template_count": len(panel),
        "warning": "Different measurement series and units are not divided or pooled.",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    args = parser.parse_args()
    print(json.dumps(summarize(args.data_dir), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

