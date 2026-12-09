# SEO Automation Toolkit

A Python + Streamlit starter app for basic on-page and technical SEO checks.

## Features
- Page title and meta description checks
- H1 and heading count analysis
- Canonical and viewport checks
- Image alt attribute review
- JSON-LD presence check
- Internal and external link inventory
- XML sitemap URL extraction
- robots.txt fetcher
- CSV export for audit results

## Run locally

Requires Python 3.9 or newer.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown by Streamlit (usually http://localhost:8501).

## GitHub upload

```bash
git init
git add .
git commit -m "Initial SEO automation toolkit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/seo-automation-toolkit.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Important
- Only scan websites you own or have permission to test.
- Respect website terms, robots.txt, rate limits, and applicable laws.
- This starter version checks one page at a time; it is not a full crawler.
- SEO thresholds are general guidelines, not Google ranking requirements.
- A JSON-LD block being present does not prove that the structured data is valid.
- Do not commit API keys, passwords, private customer data, or client secrets.
