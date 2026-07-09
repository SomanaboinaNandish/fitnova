import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def analyze_sales_call(transcript: str):

    prompt = f"""
You are an expert AI Sales Call Quality Analyst.

The transcript contains two speakers:
- Speaker A
- Speaker B

Your tasks are:

1. Identify which speaker is the Sales Agent.
2. Identify which speaker is the Customer.
3. Analyze ONLY the Sales Agent's performance.
4. Do NOT evaluate the customer.

Evaluate the following:

- Overall Sales Score (0-100)
- Communication Skills
- Rapport Building
- Objection Handling
- Closing Skills
- Customer Sentiment
- Summary
- Strengths
- Weaknesses
- Recommendations

Also detect important coaching issues.

Each issue must contain:

- severity (High / Medium / Low)
- timestamp (if available, otherwise "Unknown")
- quote (exact sentence from transcript)
- reason (why it is an issue)

Possible issue types include:

- No Needs Discovery
- Weak Rapport
- Poor Communication
- Talking Over Customer
- Over Promising
- Pressure Selling
- Poor Objection Handling
- Price Before Value
- Weak Closing
- No Next Step
- Compliance Risk

Rules:

- Return ONLY valid JSON.
- Do NOT use markdown.
- Do NOT invent timestamps.
- If timestamp is unavailable use "Unknown".
- Maximum 5 issues.
- Quote MUST come directly from the transcript.
- Severity must be exactly:
  - High
  - Medium
  - Low

Transcript:

{transcript}

Return EXACTLY this JSON:

{{
    "sales_agent": "",
    "customer": "",

    "overall_score": 0,
    "communication_score": 0,
    "rapport_building": 0,
    "objection_handling": 0,
    "closing_score": 0,

    "customer_sentiment": "",

    "summary": "",

    "strengths": [],

    "weaknesses": [],

    "recommendations": [],

    "issues": [
        {{
            "severity": "",
            "timestamp": "",
            "quote": "",
            "reason": ""
        }}
    ]
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    text = response.text.strip()

    # Remove markdown if Gemini returns it
    text = text.replace("```json", "")
    text = text.replace("```", "").strip()

    try:
        return json.loads(text)

    except json.JSONDecodeError:

        return {
            "sales_agent": "Unknown",
            "customer": "Unknown",
            "overall_score": 0,
            "communication_score": 0,
            "rapport_building": 0,
            "objection_handling": 0,
            "closing_score": 0,
            "customer_sentiment": "Unknown",
            "summary": "Unable to analyze transcript.",
            "strengths": [],
            "weaknesses": [],
            "recommendations": [],
            "issues": []
        }