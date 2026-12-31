import json
import os
import random
import requests
from google import genai
from google.genai import types

# STEP A: RETRIEVE (RAG) — Pull 1 real, recently exploited CVE from CISA's live KEV feed
def fetch_real_cisa_kev():
    base = "https://cisa.gov"
    path = "/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    url = base + path
    resp = requests.get(url, timeout=8)
    resp.raise_for_status()

    recent_kevs = resp.json().get("vulnerabilities", [])[-25:]
    kev = random.choice(recent_kevs)

    return (
        f"CVE: {kev['cveID']} | Vendor: {kev['vendorProject']} | Product: {kev['product']} | "
        f"Title: {kev['vulnerabilityName']} | Summary: {kev['shortDescription']}"
    )


# STEP B: AUGMENT & GENERATE — Wrap that real CISA CVE into a Hard Mode RiskCall card
def generate_ai_scenario():
    # 1. Grab your API key safely from PyCharm's Environment Variables
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables.")

    # 2. Initialize Gemini with a 12-second timeout so busy servers never freeze your screen
    client = genai.Client(
        api_key=api_key,
        http_options={"timeout": 12000}
    )

    # 3. Call our CISA KEV function above to fetch 1 real-world exploited CVE
    kev_context = fetch_real_cisa_kev()

    # 4. Inject {kev_context} into the prompt and lock Gemini to your exact dictionary keys
    prompt = f"""
    Build 1 realistic, Hard Mode cybersecurity incident or vulnerability management scenario
    for RiskCall grounded in this REAL CISA Known Exploited Vulnerability (KEV):
    {kev_context}

    Rules:
    - Use the exact CVE ID, vendor, and product from the CISA KEV record above (do not invent a fake CVE).
    - Anchor it in the OODA Loop and the 4 RBVM Filters (Exposure, Exploit Reality, Asset Criticality, Compensating Controls).
    - Include realistic stakeholder pushback (revenue freeze, executive call, clinical/operational uptime, or legacy fragility).
    - Provide 5 plausible choices (A, B, C, D, E) with realistic distractors ("good vs. best" traps, not silly answers).
    - If an active public-facing exploit is blocked by leadership, the winning option MUST require P1 action plus CISO escalation and formal Risk Acceptance.
    - Return ONLY valid JSON matching these exact keys:
      company, cve_id, cvss_score, ooda_observe, ooda_orient_stakeholder,
      rbvm_4_filters (keys: "1. Exposure", "2. Exploit Reality", "3. Asset Criticality", "4. Compensating Controls"),
      choices (keys: "A", "B", "C", "D", "E"),
      correct_choice (single letter A-E),
      ooda_decide_act (clear explanation of why the winning option beats the distractors).
    """

    # 5. Multi-model failover loop: tries live Gemini 3 endpoints until one succeeds
    models_to_try = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-3.1-flash-lite"]
    last_error = None

    for model_name in models_to_try:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.8,
                ),
            )
            return json.loads(response.text)
        except Exception as e:
            last_error = e
            continue

    raise last_error
