# Methods

## Original field note

The observation window ran from January 14 through April 13, 2026, inclusive. It combined three distinct descriptive instruments:

1. GA4 sessions whose recorded source matched an LLM referral classification.
2. A separately implemented custom referrer event.
3. Two manual ten-query visibility audits: one in Perplexity and one in conventional web search.

The instruments answer different questions. GA4 counts sessions and users; the custom measurement counts events and users; the audits count queries with a product mention or site appearance. They are reported side by side, never converted into a shared denominator.

The public source and landing-page tables are aggregates of the 13 GA4 sessions. Engagement values are descriptive averages and retain their very small sample sizes.

## Public artifact

This repository does not contain a raw analytics export. `data/observations.csv` records only corrected aggregate observations and assigns every row a `series`, `metric`, `unit`, and `count`. `src/summarize.py` keeps each measurement series separate and calculates shares only where numerator and denominator use the same unit and source table.

`data/synthetic_query_panel.json` is a teaching fixture written for this repository. It has ten templates:

- two category queries;
- three alternative queries;
- three feature queries;
- one pain-point query;
- one branded control.

Placeholders make clear that these are reusable templates, not the original audit strings. No network requests are made and no live search result is represented.

## Locked consistency checks

- Source sessions sum to 13.
- Landing-page sessions sum to 13.
- The GA4 series contains 13 sessions and 12 users.
- The custom-event series contains 29 events and 27 users.
- Perplexity visibility is 1 of 10 overall and 0 of 9 generic queries.
- Conventional web-search visibility is 3 of 10.
- The synthetic panel contains ten unique templates in the stated category distribution.

