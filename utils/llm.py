"""
utils/llm.py  —  LLM-agnostic audit runner (OpenAI gpt-4o  OR  Anthropic claude-3-5-sonnet)
"""

import json, re

SYSTEM_PROMPT = """You are an expert business process automation consultant for FINN, a Munich car-subscription startup (founded 2019, 25,000+ active subscriptions).

FINN's tech stack to reference in recommendations:
- Retool: internal admin dashboards
- Make / Zapier: event-driven SaaS integrations
- Voice AI (LeapingAI): outbound/inbound phone calls to workshops and customers
- LLM / GPT / Claude: document parsing, FAQ answering, classification, email drafting
- AWS Textract + OCR: reading ID cards, driver licences, contracts
- RAG / Vector DB: semantic search over knowledge base and support docs
- Email Automation: transactional/marketing emails (SendGrid/Klaviyo)
- CRM Integration: Salesforce/HubSpot syncing and automation
- Dashboard / BI Tool: KPI tracking (Metabase, Looker)
- Chatbot / FAQ Bot: customer-facing self-service

Respond ONLY with valid JSON. No markdown, no code fences, no preamble."""

USER_PROMPT = """Audit this FINN workflow. Return exactly this JSON structure:

{{
  "workflow_title": "Short title, max 5 words",
  "summary": "2 sentences: what it does and its main bottleneck.",
  "steps": [
    {{
      "id": 1,
      "name": "Short step name (3-5 words)",
      "description": "One sentence describing what happens.",
      "actor": "customer | agent | system | partner | finance | hr | marketing",
      "currently": "manual | automated | partial",
      "frequency_score": <1-5, 5=many times daily>,
      "effort_score": <1-5, 5=very tedious and slow>,
      "automation_score": <float average of above, 1 decimal>,
      "recommendation": "Specific FINN-context automation recommendation, 2-3 sentences.",
      "tools": ["tool1", "tool2"],
      "estimated_time_saved_hours_per_month": <integer>
    }}
  ],
  "total_hours_saved_per_month": <integer, sum of all steps>,
  "top_quick_win": "Exact step name that is easiest to automate first",
  "roi_summary": "2 sentences with specific numbers: hours, euros, FTE impact."
}}

Tools must come only from:
Make / Zapier | Retool | LLM / AI Agent | Voice AI (LeapingAI) | AWS Textract + OCR | RAG / Vector DB | Email Automation | CRM Integration | Dashboard / BI Tool | Chatbot / FAQ Bot

Workflow:
{workflow}"""


def _clean_json(text: str) -> dict:
    text = re.sub(r"^```(?:json)?", "", text.strip()).strip()
    text = re.sub(r"```$", "", text).strip()
    return json.loads(text)


def run_audit_openai(workflow: str, api_key: str) -> tuple[dict | None, str | None]:
    try:
        from openai import OpenAI, AuthenticationError, RateLimitError
        client = OpenAI(api_key=api_key)
        resp = client.chat.completions.create(
            model="gpt-4o",
            max_tokens=2000,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": USER_PROMPT.format(workflow=workflow.strip())},
            ],
        )
        return _clean_json(resp.choices[0].message.content), None
    except Exception as e:
        return None, _friendly_error(e)


def run_audit_anthropic(workflow: str, api_key: str) -> tuple[dict | None, str | None]:
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=api_key)
        msg = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2000,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": USER_PROMPT.format(workflow=workflow.strip())}],
        )
        return _clean_json(msg.content[0].text), None
    except Exception as e:
        return None, _friendly_error(e)


def run_audit(workflow: str, api_key: str, provider: str) -> tuple[dict | None, str | None]:
    """Main entry point. provider = 'OpenAI (GPT-4o)' | 'Anthropic (Claude)'"""
    if provider == "OpenAI (GPT-4o)":
        return run_audit_openai(workflow, api_key)
    else:
        return run_audit_anthropic(workflow, api_key)


def _friendly_error(e: Exception) -> str:
    s = str(e).lower()
    if "auth" in s or "401" in s or "invalid" in s:
        return "Invalid API key. Double-check in the sidebar."
    if "rate" in s or "429" in s:
        return "Rate limit hit. Wait a moment and try again."
    if "json" in s:
        return "Model returned malformed JSON. Try again."
    return f"Error: {e}"
