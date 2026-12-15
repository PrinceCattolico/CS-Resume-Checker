# CS-Resume-Checker

[![Tests](https://github.com/PrinceCattolico/CS-Resume-Checker/actions/workflows/tests.yml/badge.svg)](https://github.com/PrinceCattolico/CS-Resume-Checker/actions/workflows/tests.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-111111)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/PrinceCattolico/CS-Resume-Checker)

A Python and SQLite tool that scores resumes against job descriptions and tracks recurring skill gaps across target roles.

![CS-Resume-Checker Dashboard](docs/dashboard.png)

## What It Does

- **Weighted ATS scoring (0–100):** Combines canonical skill coverage, TF/cosine keyword overlap, and resume structure checks (sections, metrics, action verbs, length).
- **Normalized SQLite schema (`sql/schema.sql`):** Stores resumes, versions, job postings, extracted skills, and per-run match details.
- **SQL analytics (`sql/analytics.sql`):** Uses CTEs and window functions (`DENSE_RANK()`, `ROW_NUMBER()`, `LAG()`) to rank missing skills across all saved postings, measure demand vs. coverage by category, and track score changes across resume versions.
- **CLI and Flask UI:** Run comparisons from the terminal or use the local web dashboard with CSV and JSON exports.

## Quick Start

```bash
git clone https://github.com/PrinceCattolico/CS-Resume-Checker.git
cd CS-Resume-Checker

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

Initialize the database and load the sample dataset:

```bash
python -m ats_matcher init
python -m ats_matcher seed
```

### CLI Usage

```bash
# Top missing skills across all saved roles
python -m ats_matcher gaps

# Ranked match history
python -m ats_matcher history

# Match a resume (.txt, .md, or optional .pdf/.docx) against a job description
python -m ats_matcher match \
  --resume path/to/resume.txt \
  --jd path/to/job.txt \
  --title "Junior Data Engineer" \
  --company "Acme Corp" \
  --version v2

# Export match history to CSV
python -m ats_matcher export --out exports/ats_matches.csv
```

### Web Dashboard

```bash
python -m ats_matcher web
# http://127.0.0.1:5001
```

## Configuration

Copy `.env.example` to `.env` if you want to override `ATS_DB_PATH` or `FLASK_PORT`.

## Project Structure

```text
CS-Resume-Checker/
├── ats_matcher/
│   ├── cli.py          # Command-line interface
│   ├── config.py       # Environment configuration loader
│   ├── db.py           # SQLite storage and query runner
│   ├── matcher.py      # Skill taxonomy, cosine similarity, ATS scoring
│   └── web.py          # Flask dashboard and JSON API
├── sql/
│   ├── schema.sql      # Relational DDL and v_match_summary view
│   ├── seed.sql        # Sample resume and job postings
│   └── analytics.sql   # CTE and window-function queries
├── templates/          # Jinja2 templates
├── static/             # Stylesheet
├── docs/               # Dashboard screenshot
└── tests/              # Unit tests
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
