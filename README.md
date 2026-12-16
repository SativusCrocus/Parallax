# Parallax

**A browser-based workspace for reviewing public sources and documenting evidence.**

Search Wikipedia, Wikidata, Open Library and Crossref in parallel. Follow each source link, record an assessment, and export the evidence as CSV, JSON or a printable report.

## Quick start

Download `public/index.html` and open it in a current browser. No installation, account, API key or server is required. Live queries need internet access. Select **NASA** to run a fresh search. The initial Ada Lovelace examples are curated samples.

## Data flow

```mermaid
flowchart TD
  A[Your browser] --> B[Selected public providers]
  B --> C[Results and original URLs]
  C --> D[Manual review and notes]
  D --> E[Local report]
  D --> F[Optional browser storage]
```

- Enabled providers receive the query and connection metadata. Avoid sensitive identifiers. Search results do not establish identity.
- Notes and history stay in memory by default. Optional persistent storage is unencrypted. Clear session removes stored records. Exports remain on your device.
- A failed provider is marked unavailable. Results are limited to eight per provider. No automated phone, email or username footprint checks are included.

## Deployment

Vercel serves only `public/`. The CSP in `vercel.json` pins the inline script with SHA-256. Run `python3 check.py --update` after reviewing script changes and `python3 check.py` before pushing.
