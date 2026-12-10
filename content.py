"""All copy for the mock, in one place.

Source: "Always On. Always Connected. Always Resilient. Messaging Grid", first draft,
8 Dec 2026 (client). Lines taken from the grid are used as written, with dashes
swapped for commas. Solution-page detail and "what we add" columns are draft copy
written for the mock and are flagged with review notes on the pages.
"""

# --------------------------------------------------------------------------
# Platform message
# --------------------------------------------------------------------------
HOOK = "The enterprise can't pause."
PROMISE = "So we build it to never have to."
UMBRELLA = "Always On. Always Connected. Always Resilient."
PITCH_OPEN = "Every enterprise now runs around the clock, across more systems, under more threat."
PITCH = ("NTT DATA designs, builds and runs the ServiceNow foundation that keeps it going: autonomous operations "
         "that fix issues before people notice, an AI front door that gets work done in one place, and resilience "
         "across operations, cyber, risk and AI. Built once, tuned for your industry.")
POSITIONING = ("For enterprises that cannot afford to stop, NTT DATA builds and runs an enterprise on ServiceNow that "
               "runs itself, connects every employee to every system, and absorbs disruption. One foundation, tuned for every industry.")
CLOSING = "We enable the Always On. Always Connected. Always Resilient. Enterprise. In every industry."
BOILERPLATE = ("NTT DATA's Global ServiceNow Practice helps enterprises that cannot afford to stop. As a ServiceNow Global "
               "Elite Partner, we design, build and run one foundation that keeps the business Always On, through autonomous "
               "operations; Always Connected, through an AI front door for every employee; and Always Resilient, across "
               "operational, cyber, risk and AI control. Built once and tuned for every industry, it lets organisations move "
               "faster with confidence, whatever comes next.")
ECOSYSTEM = ["ServiceNow", "Armis", "Veza", "Moveworks"]
PAPER = "Always On. Always Connected. Always Resilient."
PAPER_SUB = "The NTT DATA Global ServiceNow Practice paper"
REPORT = "NTT DATA ServiceNow Insights and Vision Report 2026/27"

# --------------------------------------------------------------------------
# The three pillars
# --------------------------------------------------------------------------
PILLARS = {
    "on": {
        "num": "01", "name": "Always On", "word": "On", "route": "always-on", "var": "var(--p-on)",
        "theme": "Autonomous operations",
        "asks": "Will it keep running?",
        "headline": "Work that runs itself, safely, around the clock.",
        "provoke": "How many incidents did your customers find before you did?",
        "problem": "IT and operations teams firefight incidents that could have been predicted; downtime is found by customers first.",
        "deliver": "AI-driven operations that detect, decide and resolve, then learn from each event.",
        "verbs": ["Predict", "Resolve", "Improve"],
        "ticks": [
            ("Predict", "The pattern is spotted before the outage."),
            ("Resolve", "Known issues are fixed without a ticket reaching a human."),
            ("Improve", "Problems are closed at root cause, so they do not come back."),
        ],
        "value": "Fewer incidents, faster resolution, 24/7 service without 24/7 headcount.",
        "stack": ["IT Operations Management", "AIOps", "IT Service Management", "Now Assist agents"],
        "cta": "Book an autonomous operations assessment",
        "key": "Your operations should run themselves, safely, around the clock, so your people spend their time improving the business rather than rescuing it.",
        "why_now": "Estates have outgrown human-speed monitoring. Hybrid cloud, SaaS sprawl and AI workloads generate more signals than any team can triage, and every hour of downtime is visible to customers in minutes.",
        "support": [
            ("Predict", "AIOps spots the pattern before the outage: anomalies are correlated across infrastructure, apps and services.", "% of incidents detected before user impact", True),
            ("Resolve", "Agentic AI and automated runbooks fix known issues without a ticket ever reaching a human.", "% of incidents auto-resolved; MTTR reduction", True),
            ("Improve", "Every event teaches the system: problems are closed at root cause, and the CMDB stays true.", "Repeat-incident reduction", True),
            ("Safely", "Humans stay in control: guardrails, approvals and audit trails decide what AI may do on its own.", "AI actions governed via AI Control Tower", False),
        ],
        "how_title": "Detect, decide, resolve. One loop, running continuously.",
        "objections": [
            ("We're not ready for autonomous anything.", "You don't start autonomous. We start with the 20% of incidents that make up most of the volume, automate them under approval, then widen the guardrails as trust is earned."),
            ("Our CMDB is a mess.", "That's the usual starting point. A CMDB health assessment comes first, because autonomy without accurate data is just faster mistakes."),
            ("We already have monitoring tools.", "Keep them. We connect what you have into ServiceNow so signals turn into action, not just alerts."),
        ],
        "kit_headline": "The best incident is the one nobody noticed.",
        "kit_subhead": "Autonomous operations that predict, resolve and improve, around the clock.",
        "social": "24 · 7 · 365, without the firefight.",
        "decide": "Start with your top incident categories, governed by approval.",
        "expand": "Automation frees capacity for the front door.",
        "offer": ("Autonomous operations assessment", "We look at the incidents that make up most of your volume, and the health of your CMDB, and show what can safely run itself first."),
    },
    "connected": {
        "num": "02", "name": "Always Connected", "word": "Connected", "route": "always-connected", "var": "var(--p-connected)",
        "theme": "The AI front door",
        "asks": "Will my people get work done?",
        "headline": "One place to ask, act and get it done.",
        "provoke": "How many portals does it take to onboard one person?",
        "problem": "Employees chase answers across portals, inboxes and teams; requests stall between departments.",
        "deliver": "A single AI-led front door across HR, IT, Finance, Workplace, Legal, Supply chain, Frontline and Customer.",
        "verbs": ["Every employee", "Every system", "Every channel"],
        "ticks": [
            ("Every employee", "Office, frontline and field staff, in their own language."),
            ("Every system", "It acts across ServiceNow, SAP, Workday and M365 to finish the job."),
            ("Every channel", "Teams, Slack, portal, mobile, email: people ask where they already work."),
        ],
        "value": "Higher productivity, faster fulfilment, one experience instead of many.",
        "stack": ["Enterprise Service Management", "Moveworks", "Now Assist", "Integration Hub"],
        "cta": "See the AI front door in a 4-week pilot",
        "key": "Give every employee one place to ask, act and get it done, whatever the question and whichever department owns the answer.",
        "why_now": "Employees use more tools than ever but get less done through them. The work lives between departments: onboarding touches HR, IT, Facilities and Finance, and that is where requests stall. AI makes a single front door possible for the first time.",
        "support": [
            ("Every employee", "Office, frontline and field staff get the same experience, in their own language.", "Employee satisfaction / eNPS uplift", True),
            ("Every system", "The front door doesn't just answer; it acts across ServiceNow, SAP, Workday and M365 to finish the job.", "% of requests fulfilled end to end by AI", True),
            ("Every channel", "Teams, Slack, portal, mobile, email: people ask where they already work.", "Channel adoption", True),
            ("Connected work", "Behind the front door, ESM workflows link HR, IT, Finance, Legal, Workplace, Supply chain and Customer into one flow.", "Cross-department cycle-time reduction", True),
        ],
        "how_title": "The front door at the centre. Every department behind it.",
        "objections": [
            ("We've tried a chatbot. Nobody used it.", "A chatbot answers. The front door acts: it resets, orders, approves and books. Usage follows usefulness."),
            ("Our HR runs on SAP SuccessFactors.", "Keep it. The front door sits across it and ServiceNow, so employees never need to know which system holds the answer."),
            ("This is a big transformation.", "Start with one high-volume journey, such as IT and HR service, and prove value in weeks before adding departments."),
        ],
        "kit_headline": "Ask once. Done.",
        "kit_subhead": "One AI front door to every department, system and channel.",
        "social": "Every employee. Every system. Every channel.",
        "decide": "Prove one journey in weeks, then scale.",
        "expand": "The front door feeds clean data into operations.",
        "offer": ("AI front door pilot, 4 weeks", "Pick one high-volume journey, such as IT and HR service, and see the front door working for your people before you add departments."),
    },
    "resilient": {
        "num": "03", "name": "Always Resilient", "word": "Resilient", "route": "always-resilient", "var": "var(--p-resilient)",
        "theme": "Operational, cyber, risk and AI control",
        "asks": "Will it hold under pressure?",
        "headline": "Disruption absorbed. Trust protected. Proof ready.",
        "provoke": "If you were breached tomorrow, how fast could you prove control?",
        "problem": "Threats, outages and AI risk arrive faster than manual controls can respond or evidence.",
        "deliver": "An assured operating model across operational resilience, cyber, risk and AI governance.",
        "verbs": ["Withstand", "Recover", "Prove"],
        "ticks": [
            ("Withstand", "Every asset and identity in view, so exposures are closed early."),
            ("Recover", "Continuity, incident response and security operations as one workflow."),
            ("Prove", "Evidence is collected as work happens."),
        ],
        "value": "Less disruption, faster recovery, audit-ready evidence for regulators and boards.",
        "stack": ["Security Operations", "Integrated Risk Management", "Business Continuity Management", "AI Control Tower", "Armis", "Veza"],
        "cta": "Run a resilience and AI control assessment",
        "key": "Absorb disruption, protect trust and have the proof ready, across operations, cyber, risk and the AI you now depend on.",
        "why_now": "Regulators expect operational resilience to be demonstrated, not claimed. Attack surfaces now include OT, connected devices and machine identities. And AI agents are making decisions that boards must be able to account for.",
        "support": [
            ("Withstand", "See every asset (IT, OT, IoT, medical) and every identity, human and machine, so exposures are closed before they are exploited.", "Asset visibility coverage; exposure reduction", True),
            ("Recover", "Business continuity, incident response and security operations run as one workflow, with critical services mapped end to end.", "Recovery time vs tolerance", True),
            ("Prove", "Controls are tested continuously and evidence is collected as work happens, so audits become a report, not a project.", "Audit preparation time saved", True),
            ("AI control", "Every AI model and agent is inventoried, risk-assessed and governed through AI Control Tower, with NTT DATA able to run the AI assurance function as a service.", "AI assets under governance", True),
        ],
        "how_title": "Four domains, closing into one ring.",
        "objections": [
            ("We already have a SOC and a GRC tool.", "Good. We connect them so a vulnerability, an incident and a control failure are one story, not three systems."),
            ("AI governance can wait.", "Your people are already using AI. Without an inventory you can't evidence control when the regulator or board asks."),
            ("OT is the plant team's problem.", "Not when a cyber incident stops production. Armis and Veza give IT and OT one view of assets and access."),
        ],
        "kit_headline": "Ready before it happens.",
        "kit_subhead": "Withstand, recover and prove control across operations, cyber, risk and AI.",
        "social": "Disruption absorbed. Trust protected. Proof ready.",
        "decide": "Assess first, then run it as a managed service.",
        "expand": "Resilience governs both.",
        "offer": ("Resilience and AI control assessment", "A view across operational, cyber, risk and AI control: what you can withstand, how fast you recover and what you can prove today."),
    },
}
ORDER = ["on", "connected", "resilient"]
# Solutions that sit under all three pillars (the "run" service).
RUN = {"name": "All three pillars", "var": "var(--sky)", "route": "foundation"}

# --------------------------------------------------------------------------
# Audience grid: (label, id, what keeps them up, entry pillar, what each pillar says)
# --------------------------------------------------------------------------
AUDIENCES = [
    ("Board / CEO", "board", "Can the business keep trading through anything?", "resilient",
     {"on": "Operations that don't depend on heroics.", "connected": "A workforce that moves at the speed of the business.", "resilient": "Evidence that risk is under control, on demand."}),
    ("CFO", "cfo", "Cost to run, cost of downtime.", "on",
     {"on": "Run 24/7 without scaling headcount.", "connected": "Fewer handoffs, lower cost per request.", "resilient": "Avoid outage and breach costs; fewer audit findings."}),
    ("CIO", "cio", "Delivering more with a stretched team.", "on",
     {"on": "Incidents fixed before users call.", "connected": "One platform, not ten portals.", "resilient": "Assured AI and services you can stand behind."}),
    ("CISO", "ciso", "Visibility and control across IT, OT and identity.", "resilient",
     {"on": "Faster detection-to-resolution.", "connected": "Security requests routed in one place.", "resilient": "See every asset, govern every identity, prove every control."}),
    ("COO / Ops leader", "coo", "Production and service continuity.", "on",
     {"on": "Predict and prevent operational disruption.", "connected": "Frontline and supply chain connected to the back office.", "resilient": "Recover in minutes, not days."}),
    ("CHRO / Employee experience", "chro", "Employee productivity and experience.", "connected",
     {"on": "Services that just work.", "connected": "Ask once, get it done, any channel.", "resilient": "Trusted AI with guardrails employees can rely on."}),
]

# --------------------------------------------------------------------------
# Industry overlays: (industry, lead pillar, tuned message)
# --------------------------------------------------------------------------
INDUSTRIES = [
    ("Financial Services", "resilient", "Meet operational resilience rules with evidence on demand, not in a scramble."),
    ("Insurance", "connected", "Claims, policy and service teams working from one front door."),
    ("Life Sciences", "resilient", "Hold the line on GxP production: protect the plant, prove control."),
    ("MedTech", "resilient", "Secure connected devices and keep quality evidence audit-ready."),
    ("Food + Beverage", "on", "Keep lines running and recalls traceable, around the clock."),
    ("Manufacturing", "resilient", "See and secure every OT asset; recover production fast."),
    ("Industrial Equipment", "on", "Predict failures across the installed base before customers feel them."),
    ("Healthcare Provider", "connected", "Give clinicians and staff one place to get help, so time goes to patients."),
    ("Telecommunications", "on", "Resolve network and billing issues before they become complaints."),
    ("Technology Providers", "connected", "Scale customer and employee service without scaling cost."),
    ("Media", "on", "Keep content and platforms live for audiences who never log off."),
]

# --------------------------------------------------------------------------
# The foundation: solution areas by pillar (draft detail, flagged on the pages)
# --------------------------------------------------------------------------
PRODUCT_HEAD = ("What is in it", "Product", "What it does", "What we add")
SERVICE_HEAD = ("What is included", "Service", "What it covers", "How we work")
AREA_HEAD = ("Departments behind the front door", "Area", "What it covers", "How we work")

SOLUTIONS = [
    # ---- Always On
    {
        "slug": "it-operations-and-aiops", "title": "IT operations and AIOps", "pillar": "on", "also": "security-operations",
        "summary": "Anomalies correlated across infrastructure, apps and services, so the pattern is spotted before the outage.",
        "lede": "AIOps spots the pattern before the outage. We connect the monitoring you already have into ServiceNow, so signals turn into action, not just alerts.",
        "chips": ["IT Operations Management", "AIOps", "CMDB"],
        "outcomes": [
            ("Predict", "AIOps spots the pattern before the outage: anomalies are correlated across infrastructure, apps and services."),
            ("Keep the tools you have", "We connect your existing monitoring into ServiceNow, so signals turn into action, not just alerts."),
            ("A CMDB that stays true", "A CMDB health assessment comes first, because autonomy without accurate data is just faster mistakes."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("IT Operations Management", "Discovery, service mapping and event management for the services your business depends on.", "Monitoring-tool integration and a service map agreed with the owner of each service."),
            ("AIOps", "Correlates events and detects anomalies across infrastructure, apps and services.", "Tuning against your incident history, so alerts point to a cause your teams can act on."),
            ("CMDB", "A single configuration record of your services and what they depend on.", "A CMDB health assessment, a data model and the governance that keeps it accurate."),
        ],
    },
    {
        "slug": "it-service-management", "title": "IT service management", "pillar": "on", "also": "ai-front-door",
        "summary": "Incidents, problems and changes in one place, with known issues fixed before they reach a human.",
        "lede": "Incidents, problems and changes in one place. Known issues are fixed by automated runbooks, and each one makes the next less likely.",
        "chips": ["IT Service Management", "Now Assist", "Automated runbooks"],
        "outcomes": [
            ("Resolve", "Agentic AI and automated runbooks fix known issues without a ticket ever reaching a human."),
            ("Improve", "Every event teaches the system: problems are closed at root cause, so the same incident does not come back."),
            ("24/7 service without 24/7 headcount", "Routine work runs itself, so your people spend their time improving the business rather than rescuing it."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("IT Service Management", "Incident, problem, change and request management, with a service portal.", "Process design, migration from legacy tools and service desk onboarding."),
            ("Now Assist", "Generative AI skills inside the workflow: summarise, suggest a resolution, draft knowledge.", "Use-case selection, data readiness checks and adoption measurement."),
            ("Automated runbooks", "Known fixes captured as workflows that run when the pattern recurs.", "A runbook library built from your top incident categories, released under approval."),
        ],
    },
    {
        "slug": "ai-agents", "title": "Now Assist and AI agents", "pillar": "on", "also": "ai-control",
        "summary": "AI agents that detect, decide and resolve, inside guardrails your people set.",
        "lede": "AI agents that detect, decide and resolve. Humans stay in control: guardrails, approvals and audit trails decide what AI may do on its own.",
        "chips": ["Now Assist agents", "Now Assist", "Guardrails and approvals"],
        "outcomes": [
            ("Start with the top 20%", "You don't start autonomous. We start with the 20% of incidents that make up most of the volume, automate them under approval, then widen the guardrails as trust is earned."),
            ("Humans stay in control", "Guardrails, approvals and audit trails decide what AI may do on its own."),
            ("Governed from day one", "AI actions are governed via AI Control Tower, so every agent has an owner and a record."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Now Assist agents", "AI agents that work across ServiceNow workflows to complete multi-step tasks.", "Agent design, guardrails, testing and human approval points."),
            ("Now Assist", "Generative AI skills built into ServiceNow workflows: summarise, draft, search and resolve.", "Use-case selection, data readiness checks and adoption measurement."),
            ("Guardrails and approvals", "Rules for what an agent may do alone and what needs a person.", "An approval model agreed with service owners and reviewed as trust is earned."),
        ],
    },
    # ---- Always Connected
    {
        "slug": "ai-front-door", "title": "The AI front door", "pillar": "connected", "also": "ai-agents",
        "summary": "One place to ask, act and get it done, in the channels people already use.",
        "lede": "One place to ask, act and get it done, whatever the question and whichever department owns the answer.",
        "chips": ["Moveworks", "Now Assist", "Teams, Slack, portal, mobile, email"],
        "outcomes": [
            ("Every employee", "Office, frontline and field staff get the same experience, in their own language."),
            ("Every system", "The front door doesn't just answer; it acts across ServiceNow, SAP, Workday and M365 to finish the job."),
            ("Every channel", "Teams, Slack, portal, mobile, email: people ask where they already work."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Moveworks", "The AI assistant behind the front door: people ask in their own words, and it acts across connected systems.", "Journey design, language coverage and the connections to your systems of record."),
            ("Now Assist", "Generative AI skills built into ServiceNow workflows: summarise, draft, search and resolve.", "Use-case selection, data readiness checks and adoption measurement."),
            ("Channels", "Teams, Slack, portal, mobile and email, so people ask where they already work.", "Channel set-up and adoption support for each group of employees."),
        ],
    },
    {
        "slug": "enterprise-service-management", "title": "Enterprise service management", "pillar": "connected", "also": "it-service-management",
        "summary": "Behind the front door, workflows link HR, IT, Finance, Legal, Workplace, Supply chain and Customer into one flow.",
        "lede": "The work lives between departments. Behind the front door, ESM workflows link HR, IT, Finance, Legal, Workplace, Supply chain and Customer into one flow.",
        "chips": ["Enterprise Service Management", "HR, Finance, Legal, Workplace", "Supply chain, Frontline, Customer"],
        "outcomes": [
            ("Connected work", "Behind the front door, ESM workflows link HR, IT, Finance, Legal, Workplace, Supply chain and Customer into one flow."),
            ("Where requests stall", "Onboarding touches HR, IT, Facilities and Finance, and that is where requests stall. ESM runs it as one journey."),
            ("Start with one journey", "Start with one high-volume journey, such as IT and HR service, and prove value in weeks before adding departments."),
        ],
        "head": AREA_HEAD,
        "rows": [
            ("HR and Workplace", "Employee cases, knowledge, journeys such as onboarding, and workplace requests.", "Journey design with HR and facilities owners, starting with the highest-volume requests."),
            ("Finance, Legal and Supply chain", "Requests, approvals and exceptions run as governed workflows.", "Process design with each function, connected to the systems of record they already use."),
            ("Frontline and Customer", "Service for frontline staff and customers, connected to the back office.", "One flow from the first request to the team that resolves it."),
        ],
    },
    {
        "slug": "connected-systems", "title": "Connected systems", "pillar": "connected", "also": "it-operations-and-aiops",
        "summary": "The front door acts across ServiceNow, SAP, Workday and M365, so people never need to know which system holds the answer.",
        "lede": "The front door acts across ServiceNow, SAP, Workday and M365, so employees never need to know which system holds the answer.",
        "chips": ["Integration Hub", "SAP and Workday", "Microsoft 365"],
        "outcomes": [
            ("Keep what works", "Your HR runs on SAP SuccessFactors? Keep it. The front door sits across it and ServiceNow."),
            ("Acts, not just answers", "A chatbot answers. The front door acts: it resets, orders, approves and books."),
            ("Clean data, flowing back", "The front door feeds clean data into operations, which gives autonomous operations more to work with."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Integration Hub", "Connects ServiceNow workflows to the other systems that hold your data.", "Integration design and reusable connections, tested with the system owners."),
            ("SAP and Workday", "HR, finance and procurement transactions completed in the system of record.", "SAP and Workday process knowledge, so requests finish where the data lives."),
            ("Microsoft 365", "Requests raised and completed in Teams and the tools people already use.", "Channel set-up and adoption support for each group of employees."),
        ],
    },
    # ---- Always Resilient
    {
        "slug": "security-operations", "title": "Security operations and exposure", "pillar": "resilient", "also": "it-operations-and-aiops",
        "summary": "Every asset and every identity in view, so exposures are closed before they are exploited.",
        "lede": "See every asset (IT, OT, IoT, medical) and every identity, human and machine, so exposures are closed before they are exploited.",
        "chips": ["Security Operations", "Armis", "Veza"],
        "outcomes": [
            ("Withstand", "See every asset (IT, OT, IoT, medical) and every identity, human and machine, so exposures are closed before they are exploited."),
            ("One story, not three systems", "We connect your SOC and GRC tools, so a vulnerability, an incident and a control failure are one story."),
            ("IT and OT in one view", "A cyber incident can stop production. Armis and Veza give IT and OT one view of assets and access."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Security Operations", "Security incident and vulnerability response, prioritised by the services at risk.", "Integration with your SOC tools, and playbooks written with your security team."),
            ("Armis", "Visibility of every asset: IT, OT, IoT and medical devices.", "Asset data connected to ServiceNow, so exposures become prioritised work."),
            ("Veza", "Visibility of every identity and its access, human and machine.", "Access findings routed to owners and tracked to closure."),
        ],
    },
    {
        "slug": "risk-and-continuity", "title": "Risk and business continuity", "pillar": "resilient", "also": "ai-control",
        "summary": "Controls tested continuously and evidence collected as work happens, so audits become a report, not a project.",
        "lede": "Business continuity, incident response and security operations run as one workflow, with the evidence collected as work happens.",
        "chips": ["Integrated Risk Management", "Business Continuity Management", "Operational resilience"],
        "outcomes": [
            ("Recover", "Business continuity, incident response and security operations run as one workflow, with critical services mapped end to end."),
            ("Prove", "Controls are tested continuously and evidence is collected as work happens, so audits become a report, not a project."),
            ("Evidence on demand", "Boards and regulators get evidence that risk is under control, on demand, not in a scramble."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Integrated Risk Management", "Risks, controls and policies in one register, with controls tested continuously.", "Control frameworks mapped to what your regulators ask for, with reporting for your board."),
            ("Business Continuity Management", "Impact analysis, continuity plans and exercises for critical services.", "Critical services mapped end to end, and plans tested against your tolerances."),
            ("Operational resilience", "Continuity, incident response and security operations run as one workflow.", "An operating model that names who acts, and in what order, when a critical service is at risk."),
        ],
    },
    {
        "slug": "ai-control", "title": "AI control", "pillar": "resilient", "also": "ai-agents",
        "summary": "Every AI model and agent inventoried, risk-assessed and governed through AI Control Tower.",
        "lede": "AI agents are making decisions that boards must be able to account for. Every AI model and agent is inventoried, risk-assessed and governed through AI Control Tower.",
        "chips": ["AI Control Tower", "AI assurance service", "Guardrails for agents"],
        "outcomes": [
            ("Every model and agent in view", "Every AI model and agent is inventoried, risk-assessed and governed through AI Control Tower."),
            ("Assurance as a service", "NTT DATA can run the AI assurance function for you as a service."),
            ("Ready when the board asks", "Your people are already using AI. Without an inventory you can't evidence control when the regulator or board asks."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("AI Control Tower", "A central place to inventory, govern and measure AI models and agents.", "An AI governance framework, risk classification and the reporting your board needs."),
            ("AI assurance service", "Ongoing review of AI assets, risks and controls.", "Run by NTT DATA as a managed function, with named owners on your side."),
            ("Guardrails for agents", "Approvals and audit trails that decide what AI may do on its own.", "Guardrails set with service owners and widened as trust is earned."),
        ],
    },
    # ---- Across all three
    {
        "slug": "managed-services", "title": "Run: managed services", "pillar": "run", "also": "it-service-management",
        "summary": "We run it as well as build it: operations, upgrades and improvement under one team.",
        "lede": "We run it as well as build it. The team that designs and builds your foundation is prepared to operate it.",
        "chips": ["Platform operations", "Release upgrades", "Continuous improvement"],
        "outcomes": [
            ("We run what we build", "The team that designs and builds your foundation is prepared to operate it, so nothing is handed over a wall."),
            ("A platform that stays current", "ServiceNow ships two family releases a year. We plan, test and deploy each one for you."),
            ("Assess first, then run", "Start with an assessment, then hand day-to-day running to us as a managed service."),
        ],
        "head": SERVICE_HEAD,
        "rows": [
            ("Platform operations", "Administration, monitoring, instance health and user support.", "A named service manager and a global team following the sun."),
            ("Release upgrades", "Impact analysis, regression testing and deployment for each ServiceNow family release.", "Automated test packs built once and reused at every upgrade."),
            ("Continuous improvement", "An enhancement backlog, roadmap reviews and adoption reporting.", "Regular reviews with your product owners to agree what ships next."),
        ],
    },
]
SOL = {s["slug"]: s for s in SOLUTIONS}

# --------------------------------------------------------------------------
# Proof: stories published on nttdata.com, mapped to the nearest pillar
# --------------------------------------------------------------------------
STORIES = [
    {"slug": "novavax", "industry": "Life sciences", "pillar": "on",
     "title": "Novavax boosts efficiency and productivity with ServiceNow",
     "fact": "Novavax upgraded its ServiceNow IT Service Management platform with NTT DATA.",
     "products": ["IT Service Management"], "related": ["it-service-management", "managed-services"]},
    {"slug": "cary-north-carolina", "industry": "Public sector", "pillar": "on",
     "title": "Cary, North Carolina innovates IT operations with ServiceNow",
     "fact": "Cary, North Carolina deployed ServiceNow IT Service Management, IT Operations Management and hardware asset management with NTT DATA.",
     "products": ["IT Service Management", "IT Operations Management", "Hardware Asset Management"], "related": ["it-service-management", "it-operations-and-aiops"]},
    {"slug": "energy-it-operations", "industry": "Energy", "pillar": "resilient",
     "title": "Major energy organisation optimises IT operations with ServiceNow",
     "fact": "A major energy sector organisation worked with NTT DATA to optimise productivity, cost, security and resilience.",
     "products": [], "related": ["it-operations-and-aiops", "security-operations"]},
]

# --------------------------------------------------------------------------
# Delivery: "We design it, build it and run it"
# --------------------------------------------------------------------------
DELIVERY = [
    ("Design", "Assess where you are and design the foundation around the three pillars, starting where the value is clearest."),
    ("Build", "Configure, integrate and test in releases your teams can absorb, with the partner ecosystem already connected."),
    ("Run", "Operate, support and improve it as a managed service. We run it as well as build it."),
]

COUNTRIES = ["United Kingdom", "Germany", "Netherlands", "Belgium", "Denmark", "United States", "Japan", "Other"]
