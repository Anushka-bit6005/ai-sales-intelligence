import json
import re
from typing import Any, Dict

import google.generativeai as genai
from analyzer import configure_gemini

OUTREACH_PROMPT = """
You are an expert B2B technology sales copywriter.

Generate personalized, insight-led outreach for the following company.

Company:
{company_name}

Industry:
{industry}

Company Size:
{company_size}

ICP Fit:
{icp_fit}

ICP Score:
{icp_score}

Potential Pain Points:
{pain_points}

Potential Recommended Solution:
{recommended_solution}

Why This Company May Be Relevant:
{why_this_company}

IMPORTANT:
- Do not make unsupported factual claims.
- Do not pretend you have verified information that was not provided.
- Keep the email concise and professional.
- Do not sound like spam.
- Focus on starting a conversation rather than aggressively selling.
- The LinkedIn message should be shorter than the email.
- Return ONLY valid JSON.

Return exactly:

{{
  "email": {{
    "subject": "",
    "body": ""
  }},
  "linkedin": "",
  "discovery_questions": [
    "",
    "",
    ""
  ]
}}
"""


def clean_json_response(raw_text: str) -> str:
    """Removes markdown code fences and cleans leading/trailing whitespace."""
    raw_text = raw_text.strip()
    raw_text = re.sub(r"^```(?:json)?\s*", "", raw_text, flags=re.IGNORECASE)
    raw_text = re.sub(r"\s*```$", "", raw_text)
    return raw_text.strip()


def generate_outreach(
    company_name: str,
    industry: str,
    company_size: str,
    analysis: Dict[str, Any],
) -> Dict[str, Any]:
    """Generate personalized outreach content based on analysis results."""
    configure_gemini()

    model = genai.GenerativeModel(
        model_name="gemini-3.6-flash",
        generation_config={"response_mime_type": "application/json"},
    )

    pain_points_summary = "; ".join(
        [
            point.get("title", "")
            for point in analysis.get("pain_points", [])
        ]
    )

    recommended_solution = analysis.get("recommended_solution", {})

    prompt = OUTREACH_PROMPT.format(
        company_name=company_name,
        industry=industry,
        company_size=company_size,
        icp_fit=analysis.get("icp_fit", "MEDIUM"),
        icp_score=analysis.get("icp_score", 0),
        pain_points=pain_points_summary,
        recommended_solution=recommended_solution.get("name", ""),
        why_this_company=analysis.get("why_this_company", ""),
    )

    response = model.generate_content(prompt)

    if not response.text:
        raise ValueError("Received an empty response from Gemini.")

    raw_text = clean_json_response(response.text)

    try:
        return json.loads(raw_text)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Gemini returned invalid outreach JSON: {error}\nRaw output: {raw_text}"
        ) from error