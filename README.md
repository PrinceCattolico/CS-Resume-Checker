# ATS Resume Matcher & Skill-Gap Warehouse

[![Tests](https://github.com/PrinceCattolico/CS-Resume-Checker/actions/workflows/tests.yml/badge.svg)](https://github.com/PrinceCattolico/CS-Resume-Checker/actions/workflows/tests.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-22c55e)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/PrinceCattolico/CS-Resume-Checker)

A privacy-first **Python + SQL** tool that scores your resume against job descriptions, detects missing technical skills, and builds a local **SQL skill-gap warehouse** so you can see which skills are costing you the most matches across all target roles.

> **100% Keyless & Public-Safe:** Runs completely locally with SQLite—no external API keys or paid services required.

---

## Features

- **Weighted ATS Match Scoring (0–100):** Combines normalized Skill Coverage, Keyword Cosine Similarity, and ATS Structure checks (standard sections, quantified metrics, action verbs, optimal length).
- **Normalized SQL Warehouse (`sql/schema.sql`):** Tracks resumes, versions, job postings, canonical skills, and per-run matched/missing/bonus skills.
- **SQL Analytics (`sql/analytics.sql`):** Includes CTEs and window functions (`DENSE_RANK()`, `ROW_NUMBER()`, `LAG()`) for:
  - Top missing skills across all target roles
  - Skill demand vs. coverage by category
  - Resume score improvements across versions
- **CLI + Flask Web Dashboard:** Use it from your terminal or launch a clean local web dashboard with interactive forms, CSV export, and JSON API endpoints.

---

## Quick Start

### 1. Clone the repository & set up a virtual environment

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

### 2. Initialize & seed demo data

```bash
python -m ats_matcher init
python -m ats_matcher seed
```

### 3. Run CLI reports or score your own resume

```bash
# View top missing skills across all saved target roles
python -m ats_matcher gaps

# View ranked ATS match history
python -m ats_matcher history

# Score a resume file (.txt, .md, or optional .pdf/.docx) against a job description
python -m ats_matcher match \
  --resume path/to/resume.txt \
  --jd path/to/job.txt \
  --title "Junior Data Engineer" \
  --company "Acme Corp" \
  --version v2

# Export match history to CSV
python -m ats_matcher export --out exports/ats_matches.csv
```

### 4. Launch the Flask Web Dashboard

```bash
python -m ats_matcher web
# Open http://127.0.0.1:5001 in your browser
```

---

## Configuration & Secret Safety

- Copy `.env.example` to `.env` if you want to customize `ATS_DB_PATH` or `FLASK_PORT`.
- `.env` and `data/*.db` are strictly excluded in `.gitignore` so personal resumes and local settings are never committed.

---

## Project Structure

```text
CS-Resume-Checker/
├── ats_matcher/
│   ├── cli.py          # Command-line interface
│   ├── config.py       # Safe .env configuration loader
│   ├── db.py           # SQLite warehouse & SQL analytics runner
│   ├── matcher.py      # Skill taxonomy, cosine similarity & ATS scoring
│   └── web.py          # Flask web dashboard & JSON API
├── sql/
│   ├── schema.sql      # Normalized relational DDL + v_match_summary view
│   ├── seed.sql        # Public demo resume & job postings
│   └── analytics.sql   # Reusable CTE & window-function analytics queries
├── templates/          # Jinja2 HTML templates
├── static/             # Dark-mode responsive CSS
├── tests/              # Unit tests (`python -m unittest`)
├── .env.example
├── .gitignore
├── requirements.txt
└── LICENSE
```

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
