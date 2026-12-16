# Parallax 2.0

**A browser-based workspace for reviewing public sources and documenting evidence.**

Search Wikipedia, Wikidata, Open Library and Crossref in parallel. Follow each source link, record an assessment, and export the evidence as CSV, JSON or a printable report.

[Launch Parallax](https://parallax-kohl-nine.vercel.app/) · [Open self-audit](https://parallax-kohl-nine.vercel.app/audit.html)

## Private self-audit

Choose **Self-audit** to open a separate tab. Use **Try example** for fictional inputs.

| Module | Local checks |
| --- | --- |
| Email | Common ASCII format, domain and plus tags, exact mentions in pasted text |
| Username | Handle reuse, final URL segment comparison, duplicates and pasted mentions |
| Phone | International numbering patterns, region, masked preview and optional full international format |

Download both HTML files from `public/` into the same folder for offline use. The audit blocks network connections and does not persist inputs. The research console sends searches to selected providers. A plain username entered into public search is still a public query. Reports omit raw identifiers but can include domains, region and partial digits.

Results are limited to supplied material. Profile links are parsed locally. A phone match establishes neither assignment nor ownership. Use +country code and national significant number for international input. National input handling is simplified for the listed regions.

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
- A failed provider is marked unavailable. Results are limited to eight per provider. No automatic account discovery or breach lookups are included.

## Deployment

Vercel serves only `public/`. The CSP in `vercel.json` pins the inline script with SHA-256. Run `python3 check.py --update` after reviewing script changes and `python3 check.py` before pushing.

Run `node test.mjs` to test audit logic. The number patterns in public/audit.html are a modified extract of [Google libphonenumber](https://github.com/google/libphonenumber) PhoneNumberMetadata.xml (Git blob fbbd7d380c7b9628e22c16751d030e6b882fbe4d), copyright 2009 The Libphonenumber Authors, Apache 2.0. See public/phone-license.txt. Regenerate with `python3 scripts/plans.py /path/to/PhoneNumberMetadata.xml` before updating the policy hashes.
