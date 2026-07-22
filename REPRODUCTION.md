# Reproduction status

## Reproducible here

- Parse every included CSV and JSON file.
- Verify all locked aggregate counts and same-unit totals.
- Generate a deterministic JSON summary of the public aggregate artifact.
- Verify the ten-query synthetic panel's size, uniqueness, category mix, and synthetic labels.
- Run the publication-boundary scan for secret-like values, local user paths, prohibited private-data markers, symlinks, and oversized files.

## Not reproducible here

- The original analytics collection or visitor-level event stream.
- The original manual query audit.
- A historical answer-engine or web-search result page.
- Claims about causal lift, attribution capture, conversions, or source quality.

Those exclusions are intentional. Reproducing the original observations would require private analytics data, time-specific external systems, and collection configuration that this publication does not expose.

## Status vocabulary

- **Aggregate-verifiable:** reported public counts can be checked for internal consistency.
- **Method-demonstrable:** the synthetic query panel demonstrates the classification structure.
- **Not independently replicated:** the original observation cannot be rerun from this repository alone.

Current status: aggregate-verifiable and method-demonstrable; not independently replicated.

