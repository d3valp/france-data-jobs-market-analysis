
"""Analysis helpers for France data job market sample.

The dataset is synthetic but designed to mimic common French data-role postings.
Replace data/raw/sample_job_postings.csv with your own collected data when ready.
"""
from pathlib import Path
import pandas as pd

RAW_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "sample_job_postings.csv"
OUT_PATH = Path(__file__).resolve().parents[1] / "data" / "processed" / "job_postings_clean.csv"

def load_jobs(path: Path = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["posted_date"] = pd.to_datetime(df["posted_date"])
    df["salary_mid_eur"] = (df["salary_min_eur"] + df["salary_max_eur"]) / 2
    return df

def explode_skills(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.assign(skill=df["skills"].str.split(", "))
          .explode("skill")
          .loc[:, ["job_id", "title", "city", "contract_type", "seniority", "salary_mid_eur", "skill"]]
    )

def build_summary(df: pd.DataFrame) -> dict:
    skill_counts = explode_skills(df)["skill"].value_counts().head(10).to_dict()
    role_salary = df.groupby("title")["salary_mid_eur"].median().sort_values(ascending=False).round(0).to_dict()
    city_counts = df["city"].value_counts().to_dict()
    return {"top_skills": skill_counts, "median_salary_by_role": role_salary, "postings_by_city": city_counts}

def main() -> None:
    df = load_jobs()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(build_summary(df))

if __name__ == "__main__":
    main()
