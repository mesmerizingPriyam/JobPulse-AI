
import pandas as pd
import numpy as np
import random
import os
from datetime import datetime, timedelta

# Reproducible dataset
random.seed(42)
np.random.seed(42)

# Job market configuration
roles = {
    "Data Analyst": {
        "skills": ["Python", "SQL", "Excel", "Power BI", "Tableau", "Statistics"],
        "salary": (3.5, 12)
    },
    "Business Analyst": {
        "skills": ["SQL", "Excel", "Power BI", "Communication", "JIRA", "Agile"],
        "salary": (4, 14)
    },
    "Data Scientist": {
        "skills": ["Python", "SQL", "Machine Learning", "Statistics", "TensorFlow", "NLP"],
        "salary": (6, 22)
    },
    "AI Engineer": {
        "skills": ["Python", "Machine Learning", "LLMs", "LangChain", "Deep Learning", "GenAI"],
        "salary": (7, 25)
    }
}

locations = [
    "Delhi NCR", "Chandigarh", "Bengaluru",
    "Hyderabad", "Pune", "Mumbai",
    "Chennai", "Gurugram", "Noida"
]

companies = [
    "TCS", "Infosys", "Wipro", "Accenture",
    "Deloitte", "Amazon", "Microsoft",
    "Google", "IBM", "Cognizant",
    "Capgemini", "HCLTech", "Flipkart",
    "Tech Mahindra", "EY", "Genpact"
]

experience_levels = [
    "Fresher", "0-2 Years", "2-4 Years",
    "4-6 Years", "6+ Years"
]

employment_types = [
    "Full-time", "Contract", "Remote", "Hybrid"
]

industries = [
    "IT Services", "Finance", "E-commerce",
    "Healthcare", "Consulting", "Technology"
]

records = []

# Generate 1000 job listings
for i in range(1000):

    role = random.choice(list(roles.keys()))
    role_info = roles[role]

    location = random.choice(locations)
    company = random.choice(companies)
    experience = random.choice(experience_levels)

    # Select required skills
    skills = random.sample(
        role_info["skills"],
        k=random.randint(3, len(role_info["skills"]))
    )

    # Generate salary
    base_salary = random.uniform(*role_info["salary"])

    experience_multiplier = {
        "Fresher": 0.85,
        "0-2 Years": 1.0,
        "2-4 Years": 1.2,
        "4-6 Years": 1.5,
        "6+ Years": 1.8
    }

    salary_min = round(
        base_salary * experience_multiplier[experience], 2
    )

    salary_max = round(salary_min * random.uniform(1.15, 1.5), 2)

    # Generate posting date within the last 180 days
    days_ago = random.randint(0, 179)
    posting_date = datetime.today() - timedelta(days=days_ago)

    records.append({
        "job_id": i + 1,
        "job_title": role,
        "company": company,
        "location": location,
        "experience": experience,
        "salary_min_lpa": salary_min,
        "salary_max_lpa": salary_max,
        "average_salary_lpa": round(
            (salary_min + salary_max) / 2, 2
        ),
        "skills": ", ".join(skills),
        "employment_type": random.choice(employment_types),
        "industry": random.choice(industries),
        "posting_date": posting_date.strftime("%Y-%m-%d")
    })

# Convert to DataFrame
df = pd.DataFrame(records)

# Create data folder if it doesn't exist
os.makedirs("data", exist_ok=True)

# Save dataset
df.to_csv("data/jobs.csv", index=False)

print("JobPulse AI dataset generated successfully!")
print(f"Total job listings: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print("\nDataset preview:")
print(df.head())

print("\nDataset saved at: data/jobs.csv")
