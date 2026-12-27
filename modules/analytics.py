
import pandas as pd


def get_kpis(df):
    """Calculate key hiring market indicators."""

    return {
        "total_jobs": len(df),
        "average_salary": round(df["average_salary_lpa"].mean(), 2),
        "top_location": df["location"].mode()[0],
        "top_role": df["job_title"].mode()[0],
        "companies": df["company"].nunique()
    }


def get_top_roles(df):
    """Find most frequently listed job roles."""

    return (
        df["job_title"]
        .value_counts()
        .reset_index()
        .rename(columns={
            "job_title": "Job Role",
            "count": "Job Count"
        })
    )


def get_top_locations(df):
    """Find locations with the highest job listings."""

    return (
        df["location"]
        .value_counts()
        .reset_index()
        .rename(columns={
            "location": "Location",
            "count": "Job Count"
        })
    )


def get_top_skills(df):
    """Extract and rank the most demanded skills."""

    skills = (
        df["skills"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
    )

    return (
        skills.value_counts()
        .head(10)
        .reset_index()
        .rename(columns={
            "skills": "Skill",
            "count": "Demand"
        })
    )


def get_salary_by_role(df):
    """Compare average salary across job roles."""

    return (
        df.groupby("job_title")["average_salary_lpa"]
        .mean()
        .round(2)
        .reset_index()
        .sort_values("average_salary_lpa", ascending=False)
    )


def get_hiring_trends(df):
    """Analyze job postings over time."""

    data = df.copy()

    data["posting_date"] = pd.to_datetime(data["posting_date"])

    data["month"] = data["posting_date"].dt.strftime("%b %Y")

    return (
        data.groupby("month")
        .size()
        .reset_index(name="Job Listings")
    )


def get_experience_distribution(df):
    """Analyze job listings by experience."""

    return (
        df["experience"]
        .value_counts()
        .reset_index()
        .rename(columns={
            "experience": "Experience",
            "count": "Job Listings"
        })
    )


def filter_jobs(df, role=None, location=None, experience=None):

    filtered = df.copy()

    if role and role != "All":
        filtered = filtered[filtered["job_title"] == role]

    if location and location != "All":
        filtered = filtered[filtered["location"] == location]

    if experience and experience != "All":
        filtered = filtered[filtered["experience"] == experience]

    return filtered
