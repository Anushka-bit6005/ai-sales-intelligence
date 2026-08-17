import json
import os
import re
from typing import Any, Dict

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()


def configure_gemini(api_key: str = None) -> None:
    """Configures the Google Gemini API client."""
    key = api_key or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

    if not key:
        raise ValueError(
            "Missing API Key! Please set GOOGLE_API_KEY or GEMINI_API_KEY in your .env file."
        )

    genai.configure(api_key=key)


ANALYSIS_PROMPT = """
You are an AI-powered B2B sales intelligence analyst.

Your task is to analyze a prospective company and determine:
1. Whether the company appears to fit an ideal customer profile.
2. Its potential business pain points.
3. Potential AI automation opportunities.
4. A recommended solution.
5. Why the company may be worth approaching.
6. Useful discovery questions for a sales conversation.

IMPORTANT:
- Base your reasoning only on the information provided.
- Return ONLY valid JSON matching the exact schema.

Return exactly this structure:
{{
  "icp_score": 85,
  "icp_fit": "HIGH",
  "pain_points": [
    {{
      "title": "Example Pain",
      "description": "Example description"
    }}
  ],
  "automation_opportunities": [
    {{
      "title": "Example Opportunity",
      "description": "Example description"
    }}
  ],
  "recommended_solution": {{
    "name": "Solution Name",
    "reason": "Reason for recommendation"
  }},
  "why_this_company": "Key outreach angle",
  "discovery_questions": [
    "Question 1?",
    "Question 2?",
    "Question 3?"
  ]
}}

ICP score must be an integer between 0 and 100.
ICP fit must be HIGH, MEDIUM, or LOW.

Company information:
Company Name: {company_name}
Industry: {industry}
Company Size: {company_size}
Current ERP / Software: {current_software}
Business Problems: {business_problem}
Website: {website}
"""


def clean_json_response(raw_text: str) -> str:
    """Removes markdown code fences and cleans leading/trailing whitespace."""
    raw_text = raw_text.strip()
    raw_text = re.sub(r"^```(?:json)?\s*", "", raw_text, flags=re.IGNORECASE)
    raw_text = re.sub(r"\s*```$", "", raw_text)
    return raw_text.strip()


def analyze_company(
    company_name: str,
    industry: str,
    company_size: str = "",
    current_software: str = "",
    business_problem: str = "",
    website: str = "",
) -> Dict[str, Any]:
    """Analyzes prospect company details and returns structured sales intelligence JSON."""
    configure_gemini()

    model = genai.GenerativeModel(
        model_name="gemini-3.6-flash",
        generation_config={"response_mime_type": "application/json"},
    )

    prompt = ANALYSIS_PROMPT.format(
        company_name=company_name,
        industry=industry,
        company_size=company_size,
        current_software=current_software,
        business_problem=business_problem,
        website=website,
    )

    response = model.generate_content(prompt)

    if not response.text:
        raise ValueError("Received an empty response from Gemini.")

    raw_text = clean_json_response(response.text)

    try:
        return json.loads(raw_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Failed to parse Gemini response into JSON: {error}\nRaw output: {raw_text}"
        ) from error