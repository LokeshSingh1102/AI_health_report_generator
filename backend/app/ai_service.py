from groq import Groq
from dotenv import load_dotenv
import json

load_dotenv()

import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# client = OpenAI(
#     api_key=os.getenv("OPENAI_API_KEY")
# )


def generate_health_feedback(report, patient, prediction):
    prompt = f"""
    Patient Details:
    Age: {patient.age}
    Gender: {patient.gender}
    Glucose: {report.glucose}
    Haemoglobin: {report.haemoglobin}
    Cholesterol: {report.cholesterol}
    BMI: {report.bmi}

    Predicted Risk: {prediction}

    Provide:
    1. Brief explanation of the risk.
    2. Lifestyle recommendations.
    3. Preventive measures.

    Keep response under 150 words.
    Rules:
        - Do not add any special character in between
        - Do not add markdown
        - corelate the explanation
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile", messages=[{"role": "user", "content": prompt}]
    )

    raw = response.choices[0].message.content

    # jsonData = json.loads(raw)
    print(raw)

    return raw
