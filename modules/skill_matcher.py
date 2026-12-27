
import pandas as pd


def match_skills(user_skills, df):

    user_skills = {
        skill.strip().lower()
        for skill in user_skills
        if skill.strip()
    }

    results = []

    for _, job in df.iterrows():

        required_skills = {
            skill.strip().lower()
            for skill in str(job["skills"]).split(",")
        }

        matched = user_skills.intersection(required_skills)
        missing = required_skills - user_skills

        score = (
            len(matched) / len(required_skills) * 100
            if required_skills else 0
        )

        results.append({
            "Job Role": job["job_title"],
            "Company": job["company"],
            "Location": job["location"],
            "Match Score": round(score, 1),
            "Matched Skills": ", ".join(sorted(matched)),
            "Missing Skills": ", ".join(sorted(missing)),
            "Salary (LPA)": job["average_salary_lpa"]
        })

    result_df = pd.DataFrame(results)

    return result_df.sort_values(
        "Match Score",
        ascending=False
    ).reset_index(drop=True)
