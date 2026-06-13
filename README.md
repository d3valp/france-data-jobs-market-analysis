
# France Data Jobs Market Analysis

A data analyst portfolio project exploring French job postings for Data Analyst, Data Engineer, Data Scientist, BI Analyst, Analytics Engineer, and ML Engineer roles.

## Why this project exists
I wanted to understand how data roles in France differ in terms of required skills, location, contract type, seniority, and salary bands. This project turns job-search noise into structured analysis.

## Dataset
The repository includes a realistic synthetic sample of job postings in `data/raw/sample_job_postings.csv`.

In a real deployment, this file can be replaced by collected postings from public job boards or company career pages.

## Main questions
- Which skills appear most often in French data roles?
- How do Data Analyst, Data Engineer, and Data Scientist postings differ?
- Which cities have the strongest demand?
- Which roles show the highest salary ranges?

## Tools
- Python
- Pandas
- SQL
- Power BI or Tableau-ready dataset

## Repository structure
```text
data/raw/          Synthetic input data
data/processed/    Cleaned output data
src/               Python analysis scripts
sql/               SQL analysis queries
reports/           Written findings
dashboard/         Placeholder for dashboard screenshots
```

## How to run
```bash
pip install -r requirements.txt
python src/analysis.py
```

## Human note
This project is intentionally scoped like a real analyst task: a messy market question, a clear dataset, business questions, and practical insights.
