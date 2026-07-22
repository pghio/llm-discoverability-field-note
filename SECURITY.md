# Security policy

## Scope

This repository is offline analysis code and sanitized aggregate data. It has no authentication flow, network client, analytics credential, or deployment configuration.

## Reporting

Please report a suspected secret, personal-data exposure, unsafe file, or dependency issue privately to the repository owner before opening a public issue. Include the affected path and enough detail to reproduce the concern; do not include the sensitive value itself.

## Publication boundary

Pull requests must not add raw analytics exports, visitor identifiers, full referral URLs, query strings, IP addresses, user agents, credentials, original audit queries, or private product data. Run `python scripts/validate_publication.py` before proposing a release.

