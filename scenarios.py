"""
RiskCall Dojo — Data Layer (scenarios.py)
Stores the locked OODA Loop + 4-Filter RBVM ground-truth case studies.
Separated from main.py so data and game logic stay modular and clean.
"""

# MASTER LIST ('scenarios'): Square brackets [ ] hold our deck of 5 scenario dictionaries.
scenarios = [
    # --- SCENARIO 1: HIGH CVSS / INTERNAL ISOLATED DATABASE ---
    {
        # Visible context shown to the analyst upfront (Observe + Stakeholder Orient)
        "company": "MedPoint Urgent Care (12 regional clinics)",
        "cve_id": "CVE-2026-4102",
        "cvss_score": "9.8 (Critical)",
        "ooda_observe": "Remote Code Execution flaw flagged on primary database server EHR-DB-02 during peak Tuesday clinic hours.",
        "ooda_orient_stakeholder": "Clinical Ops Lead: 'Rebooting EHR-DB-02 before 8 PM shuts down patient check-in and e-prescriptions at all 12 clinics.'",

        # Nested dictionary holding the 4 RBVM Risk Filters (unlocked AFTER user answers)
        "rbvm_4_filters": {
            "1. Exposure": "Internal-only isolated VLAN; reachable only by clinic app servers (no internet ingress)",
            "2. Exploit Reality": "No active exploitation or lateral movement detected in SIEM/EDR logs",
            "3. Asset Criticality": "Tier-1 Clinical Operations (Live patient care & prescriptions)",
            "4. Compensating Controls": "Strict east-west firewall ACLs + IDS signature blocking exploit traffic until 8 PM"
        },

        # Nested dictionary holding the 5 multiple-choice options (A through E)
        "choices": {
            "A": "Trigger an emergency failover reboot immediately; CVSS 9.8 RCE overrides clinic downtime.",
            "B": "Defer the OS reboot until the 8 PM maintenance window while applying east-west firewall ACLs and IDS alerting now.",
            "C": "Place EHR-DB-02 into full network quarantine immediately until the vendor patch is applied tonight.",
            "D": "Accept the risk for 7 days until the standard Sunday monthly patch cycle so clinical workflows aren't rushed.",
            "E": "Disable external DNS resolution on EHR-DB-02 and wait until Friday night to reboot."
        },

        # Locked ground-truth answer key and post-mortem explanation
        "correct_choice": "B",
        "ooda_decide_act": "Option B wins: Options A and C cause avoidable clinical outages on an internal-only server, while D and E leave an RCE unmonitored too long."
    },

    # --- SCENARIO 2: PUBLIC-FACING ACTIVE EXPLOIT + REVENUE FREEZE ---
    {
        "company": "ShopSwift E-Commerce (Peak Black Friday Weekend)",
        "cve_id": "CVE-2026-8819",
        "cvss_score": "7.5 (High)",
        "ooda_observe": "SQL Injection flaw actively probed by automated exploiters on public-facing Checkout-API-01.",
        "ooda_orient_stakeholder": "VP of Revenue: 'We are in a strict Black Friday code freeze—taking Checkout-API-01 offline costs $12,000 per minute!'",
        "rbvm_4_filters": {
            "1. Exposure": "Public internet-facing payment API endpoint",
            "2. Exploit Reality": "Active exploit probes hitting WAF logs right now",
            "3. Asset Criticality": "Crown-jewel revenue & PCI cardholder data environment ($12k/min)",
            "4. Compensating Controls": "Emergency WAF virtual patch in block mode + formal CISO escalation if full patch is blocked"
        },
        "choices": {
            "A": "Put Checkout-API-01 into maintenance mode for 20 minutes to push the hotfix; PCI data protection overrides revenue.",
            "B": "Enable WAF logging-only mode during Black Friday so legitimate shoppers aren't false-blocked, then patch Monday.",
            "C": "Treat as P1 emergency: deploy WAF virtual patch in block mode now, escalate to CISO/log formal Risk Acceptance if code freeze blocks patching, and patch Monday.",
            "D": "Block all traffic from non-US IP ranges at the edge firewall and leave the API unpatched until next sprint.",
            "E": "Rotate the database service account password now and wait until Cyber Monday ends to address the SQLi."
        },
        "correct_choice": "C",
        "ooda_decide_act": "Option C wins: Blocking-mode WAF virtual patching stops active internet exploitation immediately while formal CISO escalation/Risk Acceptance documents the blocked patch."
    },

    # --- SCENARIO 3: FRAGILE UNBACKED-UP LEGACY SERVER ---
    {
        "company": "Apex Logistics Corp (Regional Freight Hub)",
        "cve_id": "CVE-2026-1190",
        "cvss_score": "8.8 (High)",
        "ooda_observe": "Local privilege escalation flaw detected on legacy Windows Server 2012 box (ACCT-LEGACY-01).",
        "ooda_orient_stakeholder": "Accounting Director: 'Nobody touch or reboot ACCT-LEGACY-01! The vendor is defunct, no backups exist, and a reboot might brick it.'",
        "rbvm_4_filters": {
            "1. Exposure": "Sitting on a flat internal VLAN accessible by 200+ general corporate workstations",
            "2. Exploit Reality": "Requires authenticated local/RDP foothold first (high lateral-movement value)",
            "3. Asset Criticality": "Fragile single-point-of-failure billing server with zero disaster recovery backups",
            "4. Compensating Controls": "Host/network micro-segmentation restricting access strictly to 2 accounting workstations + formal Risk Acceptance"
        },
        "choices": {
            "A": "Run an authenticated full-port vulnerability scan and push the last available legacy patch tonight.",
            "B": "Take a live disk snapshot first, then force a reboot during lunch to clear memory-resident threats.",
            "C": "Enable Windows Defender real-time scanning on the box and keep it on the flat network so accounting reports run uninterrupted.",
            "D": "Micro-segment ACCT-LEGACY-01 to allow only the 2 accounting IPs, disable unnecessary services/RDP, and file a formal Risk Acceptance & migration ticket.",
            "E": "Move ACCT-LEGACY-01 behind an internal load balancer and enforce quarterly password rotation on its local admin account."
        },
        "correct_choice": "D",
        "ooda_decide_act": "Option D wins: Micro-segmentation + formal Risk Acceptance shrinks the attack surface to 2 trusted hosts without risking hardware death on an unbacked-up OS."
    },

    # --- SCENARIO 4: LIVE C2 INTRUSION ON EXECUTIVE LAPTOP ---
    {
        "company": "NovaTech FinServ (Series B Startup)",
        "cve_id": "ALERT-EDR-904",
        "cvss_score": "N/A (Active EDR High-Severity Alert)",
        "ooda_observe": "EDR blocks an LSASS memory dump attempt followed by outbound HTTPS beaconing to an uncategorized IP on the CRO's laptop.",
        "ooda_orient_stakeholder": "Executive Assistant: 'The CRO is live on Zoom pitching Series B investors right now—do NOT disconnect his laptop!'",
        "rbvm_4_filters": {
            "1. Exposure": "Active outbound C2 beaconing over corporate/home internet",
            "2. Exploit Reality": "Confirmed post-exploitation intrusion (credential access + C2 in progress)",
            "3. Asset Criticality": "Executive identity with admin/board-level access to M365, CRM, and banking portals",
            "4. Compensating Controls": "None—active compromise overrides executive pushback; immediate EDR isolation + token revocation required"
        },
        "choices": {
            "A": "Isolate the host in EDR immediately, revoke all active SSO/OAuth tokens, force MFA reset, escalate to SOC Lead/CISO, and provision a clean loaner.",
            "B": "Sinkhole the destination C2 IP at the firewall silently so his Zoom stays up, then isolate his laptop the second the pitch ends.",
            "C": "Force a remote password reset on his M365 account now, but leave the laptop online until his 45-minute pitch finishes.",
            "D": "Run a live EDR memory acquisition and process kill on the beacon binary while keeping his network adapter active for Zoom.",
            "E": "Place his laptop into a restricted 'internet-only' guest VLAN until the investor meeting concludes."
        },
        "correct_choice": "A",
        "ooda_decide_act": "Option A wins: Active C2 and credential theft are P1 emergencies—isolate immediately, revoke active session tokens, and escalate."
    },

    # --- SCENARIO 5: MEDIUM CVSS (6.5) ON PUBLIC SSO + PUBLIC POC ---
    {
        "company": "HarborView SaaS (Cloud Infrastructure Team)",
        "cve_id": "CVE-2026-3055",
        "cvss_score": "6.5 (Medium)",
        "ooda_observe": "Session-token validation flaw disclosed on public-facing customer SSO portal; functional PoC exploit just published on GitHub.",
        "ooda_orient_stakeholder": "IT Manager: 'It's a 6.5 Medium CVSS score—our policy gives us 30 days to patch Mediums, and engineering is slammed with a release.'",
        "rbvm_4_filters": {
            "1. Exposure": "Public internet-facing multi-tenant SSO authentication gateway",
            "2. Exploit Reality": "Weaponized public PoC exploit code circulating on GitHub today",
            "3. Asset Criticality": "Crown-jewel identity provider guarding all customer production environments",
            "4. Compensating Controls": "P1 emergency hotfix + token invalidation; escalate to CISO/disclose formal Risk Acceptance if blocked"
        },
        "choices": {
            "A": "Respect the 30-day Medium SLA, add a Jira ticket to next sprint, and enable daily summary log reviews.",
            "B": "Treat as P1 emergency: deploy vendor hotfix today, invalidate active SSO tokens, hunt logs, and escalate to CISO/log Risk Acceptance if engineering blocks it.",
            "C": "Enforce step-up hardware MFA for admin accounts only while waiting 2 weeks for the next scheduled SSO maintenance window.",
            "D": "Add a WAF rate-limit rule on the `/login` endpoint and keep the 30-day Medium patch timeline.",
            "E": "Temporarily disable self-service password resets on the SSO portal until engineering patches it next month."
        },
        "correct_choice": "B",
        "ooda_decide_act": "Option B wins: Public exposure + active PoC + crown-jewel SSO makes this a P1 emergency—deploy the hotfix, invalidate tokens, and escalate if blocked."
    }
]  # <-- CLOSING BRACKET: Ends the master 'scenarios' list cleanly.
