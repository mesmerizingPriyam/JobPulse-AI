
import requests
import pandas as pd


def generate_ai_insights(df, question):
    """
    Generate hiring market insights using local Ollama.
    """

    skills = (
        df["skills"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
        .value_counts()
        .head(10)
        .to_dict()
    )

    role_data = (
        df.groupby("job_title")["average_salary_lpa"]
        .mean()
        .round(2)
        .to_dict()
    )

    location_data = (
        df["location"]
        .value_counts()
        .head(5)
        .to_dict()
    )

    context = f"""
    You are JobPulse AI, an Indian job market analyst.

    Analyze the following job market data.

    Total job listings: {len(df)}

    Most demanded skills:
    {skills}

    Average salary by role:
    {role_data}

    Top hiring locations:
    {location_data}

    User question:
    {question}

    Instructions:
    - Give concise business-oriented answers.
    - Use the supplied data.
    - Never invent statistics.
    - Clearly identify recommendations as suggestions.
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "gemma3:1b",
                "messages": [
                    {"role": "user", "content": context}
                ],
                "stream": False
            },
            timeout=90
        )

        response.raise_for_status()

        return response.json()["message"]["content"]

    except requests.exceptions.ConnectionError:
        return "Ollama is not running. Start Ollama and try again."

    except Exception as e:
        return f"AI insight generation failed: {str(e)}"
