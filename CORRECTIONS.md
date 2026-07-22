# Corrections

This package follows the corrected article and preserves the following changes explicitly.

## Removed: cross-instrument attribution ratio

An earlier draft divided 29 custom referrer events by 13 GA4 sessions and described the result as a 2.2x attribution gap and roughly 45% capture. Events and sessions are different units collected by different instruments, so that ratio is not interpretable. The corrected artifact reports both series separately.

## Removed: source-quality ranking

An earlier draft used sparse engagement averages to characterize one source as 4.4x more valuable. The strongest value was based on one session. The corrected artifact retains sample sizes and treats every source-level engagement row as descriptive only.

## Separated: answer-engine and web-search audits

The Perplexity audit found one product mention in ten queries, and that result was the branded control; the product appeared in zero of nine generic queries. A separate web-search audit found the site in three of ten queries. These are not combined into one citation rate.

## Narrowed: causal language

The observation window had no baseline, control group, or randomized change. The corrected artifact makes no causal claim about `llms.txt`, publishing cadence, structured content, or any other intervention.

