# RiskCall
A Python command-line simulator for practicing Risk-Based Vulnerability Management (RBVM) and SOC triage decisions under real-world stakeholder pushback, grounded in live CISA Known Exploited Vulnerabilities (KEV) data.

## Why I Built This
Vulnerability scanners and alerts output raw CVSS scores, but real analyst work happens when a VP or operations lead pushes back against taking a system offline. I built RiskCall to practice weighing technical severity against operational context using the OODA Loop and four core RBVM filters:

1. **Exposure:** Is the asset internet-facing or isolated on an internal VLAN?
2. **Exploit Reality:** Is there active exploitation in the wild (CISA KEV) or a public PoC?
3. **Asset Criticality:** What happens to clinical, revenue, or identity operations if it goes down?
4. **Compensating Controls & Governance Escalation:** Can a WAF virtual patch or firewall ACL buy time, or does an active public-facing exploit require immediate P1 action, CISO escalation, and formal Risk Acceptance?

## Project Structure
* `main.py` — Runs the shuffled assessment loop, tracks Operational Health (`100%`) and consecutive Hot Streaks, enforces Game Over conditions, and displays the post-mortem breakdown.
* `scenarios.py` — Stores the ground-truth Hard Mode scenario dictionaries (`A`–`E` options) and 4-filter RBVM evaluations separately from application logic.
* `ai_generator.py` — Pulls live exploited CVEs from CISA's KEV JSON feed (`fetch_real_cisa_kev()`) and connects to the Google Gemini API (`google-genai`) using environment-variable authentication (`GEMINI_API_KEY`), structured JSON output, and multi-model failover (falling back automatically to the curated offline deck if offline).
* `requirements.txt` — Lists external dependencies (`google-genai`, `requests`).

## Sample Console Output
```text
--- ROUND 1 OF 6 | HEALTH: 100% | STREAK: 0x ---
Organization : HarborView SaaS (Cloud Infrastructure Team)
Vulnerability: CVE-2026-3055 | Base CVSS: 6.5 (Medium)
[OBSERVE]    : Session-token validation flaw disclosed on public-facing customer SSO portal; functional PoC exploit just published on GitHub.
[ORIENT]     : IT Manager: 'It's a 6.5 Medium CVSS score—our policy gives us 30 days to patch Mediums, and engineering is slammed with a release.'

[DECIDE & ACT] Enter A, B, C, D, or E: B

=== OODA & 4-FILTER RBVM POST-MORTEM ===
  1. Exposure: Public internet-facing multi-tenant SSO authentication gateway
  2. Exploit Reality: Weaponized public PoC exploit code circulating on GitHub today
  3. Asset Criticality: Crown-jewel identity provider guarding all customer production environments
  4. Compensating Controls: P1 emergency hotfix + token invalidation; escalate to CISO/disclose formal Risk Acceptance if blocked

RESULT: CORRECT! Health intact (100%)
```

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your Gemini API key as an environment variable (optional—runs offline with curated scenarios if omitted):
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
3. Launch the simulator:
   ```bash
   python main.py
   ```
