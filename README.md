# LLM Discoverability Field Note

A publication-safe companion to Pete Ghiorse's 90-day field note on referrals and citation visibility from AI assistants.

This repository preserves the corrected aggregate observations while keeping visitor-level analytics, identifiers, URLs with query strings, and raw analytics exports private. It contains:

- locked aggregate counts from the January 14-April 13, 2026 observation window;
- separate summaries for GA4 sessions and a custom referrer event;
- a newly written, fully synthetic ten-query panel template;
- deterministic, network-free summary code;
- explicit limitations, corrections, provenance, and reproduction status;
- tests and a publication-boundary scan.

## Headline result

Ninety days (January 14 to April 13, 2026) of watching one early-stage consumer product try to become visible to AI assistants:

- **GA4 attributed 13 sessions from 12 users to LLM sources.** A separate browser-referrer event recorded 29 events from 27 users. These are different units and are never divided into a capture rate.
- **Perplexity surfaced the product in 1 of 10 panel queries,** and that one was the branded control. Ordinary web search surfaced it in 3 of the same 10.
- **No evidence that any assistant consumed the machine-readable context files.** The files, content, and measurement launched together, so no layer's effect can be isolated.
- **The useful output is a measurement rule,** not a traffic number: keep the series separate, preserve source-level counts, repeat a fixed query audit over time, and publish the correction when the first interpretation overreached (this one did).

Full write-up with limitations: <https://peterghiorse.com/blog/llm-discoverability-research>. Cite with `CITATION.cff`.

## Locked observations

| Measurement series | Observation | Count |
| --- | --- | ---: |
| GA4 LLM referrals | Sessions | 13 |
| GA4 LLM referrals | Users | 12 |
| Custom referrer event | Events | 29 |
| Custom referrer event | Users | 27 |
| Perplexity citation audit | Product mentions / queries | 1 / 10 |
| Generic Perplexity queries | Product mentions / queries | 0 / 9 |
| Web search audit | Site appearances / queries | 3 / 10 |

The GA4 and custom-event rows are different measurement units. This repository intentionally does not divide events by sessions or describe that quotient as an attribution gap or capture rate.

## Publication boundary

| Included | Deliberately excluded |
| --- | --- |
| Corrected aggregate counts | Visitor-level analytics and identifiers |
| Aggregate source and landing-page totals | Raw GA4 and custom-event exports |
| Sparse engagement summaries with sample sizes | Full URLs, query strings, IP addresses, or user agents |
| Synthetic query-panel templates | Actual audit queries or private product data |
| Deterministic local summary code | Credentials and analytics API code |

## Quick start

Requires Python 3.11+ and no third-party packages.

```bash
python src/summarize.py --data-dir data
python -m unittest discover -s tests -v
python scripts/validate_publication.py
```

## Repository map

- `METHODS.md` - observation and public-artifact methods.
- `LIMITATIONS.md` - limits on inference, measurement, and generalization.
- `CORRECTIONS.md` - claims removed or narrowed after review.
- `REPRODUCTION.md` - what can and cannot be reproduced.
- `PROVENANCE.md` - public source snapshot and exclusion decisions.
- `data/study_manifest.json` - locked observation contract.
- `data/observations.csv` - aggregate counts with explicit units.
- `data/source_sessions.csv` - aggregate GA4 referral sources.
- `data/landing_pages.csv` - aggregate GA4 landing-page groups.
- `data/engagement_snapshot.csv` - sparse descriptive summaries.
- `data/synthetic_query_panel.json` - new generic query templates.
- `src/summarize.py` - deterministic summary code, Apache-2.0.

## Citation and licenses

Use `CITATION.cff` when referencing this artifact. Code is licensed under Apache-2.0. Data and figures are licensed under CC BY 4.0; see `DATA_LICENSE.md`. The linked article remains subject to the website's own terms.

Canonical article: <https://peterghiorse.com/blog/llm-discoverability-research>

