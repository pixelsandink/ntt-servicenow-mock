#!/usr/bin/env python3
"""Builds index.html, the single-file clickable mock, from the parts in src/.

Run:  python3 build.py
Edit copy in the data below, layout in the template functions, styles in src/*.css.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"


def read(name):
    return (SRC / name).read_text(encoding="utf-8")


# --------------------------------------------------------------------------
# Content
# --------------------------------------------------------------------------
THEMES = {
    "agile": {
        "name": "Agile", "var": "var(--agile)", "short": "Change faster",
        "promise": "Move at the speed your market sets.",
        "lede": "Change arrives faster than annual plans allow. An agile enterprise turns a new product, policy or acquisition into a working process in weeks.",
        "fromto": [
            ("Requests scattered across email, portals and spreadsheets", "One front door for IT, HR and customer requests"),
            ("New processes wait months for development capacity", "Teams build governed apps themselves on App Engine"),
            ("Investment plans reviewed once a year", "Portfolio decisions made on live delivery data"),
            ("Customer issues passed between departments", "Service, field and back-office teams working one case"),
        ],
    },
    "resilient": {
        "name": "Resilient", "var": "var(--resilient)", "short": "Stay running",
        "promise": "Stay running when conditions change.",
        "lede": "Outages, cyber threats and supply shocks test every operating model. A resilient enterprise sees problems coming, absorbs them and recovers fast.",
        "fromto": [
            ("Hundreds of alerts and no clear cause", "Events correlated to the business service at risk"),
            ("Vulnerabilities tracked in spreadsheets", "Remediation prioritised by business impact"),
            ("Upgrades postponed because they feel risky", "Every release tested and deployed as a managed service"),
            ("Plant and IT systems monitored separately", "One view across IT and operational technology"),
        ],
    },
    "trusted": {
        "name": "Trusted", "var": "var(--trusted)", "short": "Govern with confidence",
        "promise": "Put AI to work with governance built in.",
        "lede": "AI agents now act across your workflows. A trusted enterprise can show customers, regulators and its own board exactly how they are controlled.",
        "fromto": [
            ("AI pilots that nobody has a full list of", "Every model and agent inventoried with a named owner"),
            ("Compliance evidence gathered by hand before each audit", "Controls monitored continuously, evidence collected as work happens"),
            ("Supplier risk checked once at onboarding", "Third parties assessed and monitored through their lifecycle"),
            ("A platform roadmap owned by IT alone", "Priorities agreed with the business and measured after go-live"),
        ],
    },
}
ORDER = ["agile", "resilient", "trusted"]

PRODUCT_HEAD = ("ServiceNow products we deliver", "Product", "What it does", "What we add")
SERVICE_HEAD = ("What is included", "Service", "What it covers", "How we work")

SOLUTIONS = [
    {
        "slug": "technology-experience", "title": "Technology Experience", "theme": "agile", "also": "operations-excellence",
        "summary": "Modern IT service delivery that gives you speed, agility and faster time to value.",
        "lede": "Modern IT service delivery that gives your teams speed, agility and faster time to value.",
        "chips": ["IT Service Management", "Strategic Portfolio Management", "App Engine"],
        "outcomes": [
            ("Faster resolution", "Incidents, requests and changes handled in one place, with AI summaries and suggested fixes for your service desk."),
            ("Decisions on live data", "Demand, budgets and delivery tracked together, so you fund the work that moves your strategy."),
            ("Apps without the backlog", "Teams outside IT build governed workflow apps on the platform you already own."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("IT Service Management", "Incident, problem, change and request management, with a service portal and virtual agent.", "Process design based on proven practice, migration from legacy tools and service desk onboarding."),
            ("Strategic Portfolio Management", "Aligns demand, projects, products and resources to your strategic goals.", "A portfolio operating model, planning cadences and executive reporting."),
            ("App Engine", "Low-code tools for building custom workflow apps on the Now Platform.", "A governed citizen-development model, reusable components and a centre of excellence."),
        ],
    },
    {
        "slug": "employee-experience", "title": "Employee Experience", "theme": "agile", "also": "intelligent-automation",
        "summary": "Nimble, connected workplaces, from a new starter's first day to everyday requests.",
        "lede": "Nimble, connected workplaces, from a new starter's first day to everyday requests.",
        "chips": ["HR Service Delivery", "Workplace Service Delivery", "Employee Center"],
        "outcomes": [
            ("One place to get help", "Employees find answers and raise requests across HR, IT, facilities and legal from a single portal."),
            ("Journeys in place of tickets", "Onboarding, moves and leave run as joined-up journeys across departments."),
            ("More time for people", "Routine HR cases are resolved by automation and self-service, so your HR team can focus on the conversations that need them."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("HR Service Delivery", "Case and knowledge management, employee journeys and lifecycle events for HR.", "HR process design, integration with SAP SuccessFactors and other HR systems, and change management."),
            ("Workplace Service Delivery", "Desk and room booking, visitor management and workplace requests.", "Policies set up for hybrid working and integration with building systems."),
            ("Employee Center", "A single portal for services, knowledge and communications across departments.", "Content design, branding and search tuning so people find what they need first time."),
        ],
    },
    {
        "slug": "customer-experience", "title": "Customer Experience", "theme": "agile", "also": "intelligent-automation",
        "summary": "Customer service that is efficient, connected and automated, shaped by industry know-how.",
        "lede": "Customer service that is efficient, connected and automated, shaped by experience in your industry.",
        "chips": ["Customer Service Management", "Field Service Management", "Sales and Order Management"],
        "outcomes": [
            ("Issues fixed at the source", "Customer service connects to the operations, engineering and field teams who resolve the root cause."),
            ("Right engineer, first visit", "Field work is scheduled around skills, parts and location."),
            ("Quote to cash on one platform", "Orders move from quote to fulfilment without rekeying between systems."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Customer Service Management", "Omnichannel case management, self-service and proactive service operations.", "Service model design, knowledge and portal content, and integration with your CRM and ERP."),
            ("Field Service Management", "Work order scheduling, dispatch and mobile tools for field technicians.", "Scheduling rules, mobile rollout and parts integration with your ERP."),
            ("Sales and Order Management", "Lead-to-cash workflows, including configure, price, quote and order orchestration.", "Order process design and integration with pricing, billing and fulfilment systems."),
        ],
    },
    {
        "slug": "operations-excellence", "title": "Operations Excellence", "theme": "resilient", "also": "technology-experience",
        "summary": "Service-aware operations that modernise the back office and prevent outages.",
        "lede": "Service-aware operations that modernise the back office, break down silos and prevent outages.",
        "chips": ["IT Operations Management", "IT Asset Management", "CMDB and Service Mapping"],
        "outcomes": [
            ("See every dependency", "A trusted configuration database shows which infrastructure supports which business service."),
            ("Fewer, shorter outages", "Events are correlated into a handful of actionable alerts, and known fixes run automatically."),
            ("Control of assets and cost", "Hardware, software and cloud assets are tracked from request to retirement."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("IT Operations Management", "Discovery, service mapping, event management and AIOps.", "Advanced ITOM architecture, monitoring-tool integration and automated remediation playbooks."),
            ("IT Asset Management", "Hardware, software and cloud asset lifecycle, plus licence compliance.", "Asset processes, a licence position baseline and integration with procurement."),
            ("CMDB and Service Mapping", "A single configuration record of your services and what they depend on.", "A data model aligned to the Common Service Data Model, with health dashboards and governance."),
        ],
    },
    {
        "slug": "security-operations", "title": "Security Operations", "theme": "resilient", "also": "risk-and-compliance",
        "summary": "Threats and vulnerabilities ranked by business impact and resolved from one queue.",
        "lede": "Threats and vulnerabilities ranked by business impact and resolved from one queue.",
        "chips": ["Security Incident Response", "Vulnerability Response", "Operational Technology Management"],
        "outcomes": [
            ("Respond in minutes", "Security incidents are triaged with playbooks and automation, with IT and security working the same record."),
            ("Patch what matters first", "Vulnerabilities are prioritised by the business services they put at risk."),
            ("Protect the plant floor", "Operational technology gets the same visibility and response as IT."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Security Incident Response", "Triage, playbooks and automated response for security incidents.", "Integration with your SIEM and endpoint tools, and playbooks written with your security team."),
            ("Vulnerability Response", "Imports scanner findings and prioritises remediation by asset and service criticality.", "Scanner integration, risk scoring rules and remediation workflows agreed with IT owners."),
            ("Operational Technology Management", "Inventory, vulnerability and incident management for OT environments.", "OT discovery design and plant-level operating procedures, drawing on our manufacturing experience."),
        ],
    },
    {
        "slug": "managed-services", "title": "Managed Services", "theme": "resilient", "also": "advisory-and-adoption",
        "summary": "We run, maintain and upgrade your platform so every new release lands safely.",
        "lede": "We run, maintain and upgrade your ServiceNow platform so every new release lands safely.",
        "chips": ["Platform operations", "Release upgrades", "Continuous improvement"],
        "outcomes": [
            ("A platform that stays current", "ServiceNow ships two family releases a year. We plan, test and deploy each one for you."),
            ("Predictable operations", "Day-to-day administration, monitoring and support under agreed service levels."),
            ("Steady improvement", "A managed backlog of enhancements, prioritised with your product owners."),
        ],
        "head": SERVICE_HEAD,
        "rows": [
            ("Platform operations", "Administration, monitoring, instance health and user support.", "A named service manager and a global team following the sun."),
            ("Release upgrades", "Impact analysis, regression testing and deployment for each ServiceNow family release.", "Automated test packs built once and reused at every upgrade."),
            ("Continuous improvement", "An enhancement backlog, roadmap reviews and adoption reporting.", "Regular reviews with your product owners to agree what ships next."),
        ],
    },
    {
        "slug": "intelligent-automation", "title": "Intelligent Automation", "theme": "trusted", "also": "technology-experience",
        "summary": "AI agents and end-to-end automation, with governance in place from day one.",
        "lede": "AI agents and end-to-end automation, with governance in place from day one.",
        "chips": ["Now Assist", "AI Agents", "AI Control Tower"],
        "outcomes": [
            ("AI where work happens", "Summaries, suggested resolutions and drafted content inside the workflows your teams already use."),
            ("Agents that finish the job", "AI agents plan and complete multi-step tasks across systems, with people approving what matters."),
            ("Every agent accounted for", "One inventory of AI models and agents, with owners, policies and performance in view."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Now Assist", "Generative AI skills built into ServiceNow workflows: summarise, draft, search and resolve.", "Use-case selection, data readiness checks and adoption measurement."),
            ("AI Agents", "Autonomous agents that work across ServiceNow and connected systems to complete tasks.", "Agent design, guardrails, testing and human approval points."),
            ("AI Control Tower", "A central place to govern, manage and measure AI models, agents and workflows, including third-party AI.", "An AI governance framework, risk classification and regulatory mapping."),
        ],
    },
    {
        "slug": "risk-and-compliance", "title": "Risk and Compliance", "theme": "trusted", "also": "security-operations",
        "summary": "Controls tested continuously, with risk visible to the people accountable for it.",
        "lede": "Controls tested continuously, with risk visible to the people accountable for it.",
        "chips": ["Integrated Risk Management", "Third-Party Risk Management", "Business Continuity Management"],
        "outcomes": [
            ("One view of risk", "Risks, controls, policies and issues sit in a single register, linked to the services they affect."),
            ("Evidence on demand", "Controls are monitored continuously, and audit evidence is collected as work happens."),
            ("Suppliers you can stand behind", "Third parties are assessed, tiered and monitored through their lifecycle."),
        ],
        "head": PRODUCT_HEAD,
        "rows": [
            ("Integrated Risk Management", "Policy and compliance, risk and audit management, with continuous control monitoring.", "Control framework mapping, for example ISO 27001, DORA and NIS2, and risk reporting for your board."),
            ("Third-Party Risk Management", "Supplier assessments, tiering and issue tracking across the vendor lifecycle.", "Assessment questionnaires, supplier onboarding flows and integration with procurement."),
            ("Business Continuity Management", "Business impact analysis, continuity plans and crisis exercises.", "Impact analysis workshops, and plans tied to the services in your CMDB."),
        ],
    },
    {
        "slug": "advisory-and-adoption", "title": "Advisory and Adoption", "theme": "trusted", "also": "managed-services",
        "summary": "A roadmap tied to your business goals, and people who know how to use what you build.",
        "lede": "A roadmap tied to your business goals, and people who know how to use what you build.",
        "chips": ["Strategy and roadmap", "Value realisation", "Training and adoption"],
        "outcomes": [
            ("A roadmap you can fund", "Priorities sequenced by value, with the business case to back them."),
            ("Value you can evidence", "Benefits defined up front and measured after go-live."),
            ("People ready on day one", "Role-based training and change support, so new ways of working stick."),
        ],
        "head": SERVICE_HEAD,
        "rows": [
            ("Strategy and roadmap", "A platform assessment, target operating model and sequenced roadmap.", "Workshops with business and IT leaders, starting from your goals."),
            ("Value realisation", "Benefit baselines, KPIs and tracking after each release.", "A value dashboard on the platform, reviewed with your sponsors."),
            ("Training and adoption", "Role-based training, communications and champion networks.", "Training built around your configured processes, delivered where your people are."),
        ],
    },
]
SOL = {s["slug"]: s for s in SOLUTIONS}

STORIES = [
    {"slug": "novavax", "industry": "Life sciences", "c": "var(--trusted)",
     "title": "Novavax boosts efficiency and productivity with ServiceNow",
     "fact": "Novavax upgraded its ServiceNow IT Service Management platform with NTT DATA.",
     "products": ["IT Service Management"], "related": ["technology-experience", "managed-services"]},
    {"slug": "cary-north-carolina", "industry": "Public sector", "c": "var(--agile)",
     "title": "Cary, North Carolina innovates IT operations with ServiceNow",
     "fact": "Cary, North Carolina deployed ServiceNow IT Service Management, IT Operations Management and hardware asset management with NTT DATA.",
     "products": ["IT Service Management", "IT Operations Management", "Hardware Asset Management"], "related": ["technology-experience", "operations-excellence"]},
    {"slug": "energy-it-operations", "industry": "Energy", "c": "var(--resilient)",
     "title": "Major energy organisation optimises IT operations with ServiceNow",
     "fact": "A major energy sector organisation worked with NTT DATA to optimise productivity, cost, security and resilience.",
     "products": [], "related": ["operations-excellence", "security-operations"]},
]

INDUSTRIES = [
    ("Manufacturing", "Connect the plant floor to IT, with operational technology, field service and supplier quality in one flow.", ["security-operations", "customer-experience"]),
    ("Automotive", "Manage dealer, supplier and warranty service across a global network.", ["customer-experience", "risk-and-compliance"]),
    ("Life Sciences", "Run validated workflows with audit-ready evidence for regulated environments.", ["risk-and-compliance", "technology-experience"]),
    ("Healthcare", "Give clinical teams time back by automating service requests, onboarding and equipment management.", ["employee-experience", "operations-excellence"]),
    ("Banking and Financial Services", "Meet operational resilience rules such as DORA, with service your customers notice.", ["risk-and-compliance", "customer-experience"]),
    ("Insurance", "Move claims and policy servicing forward without manual hand-offs.", ["customer-experience", "intelligent-automation"]),
    ("Energy and Utilities", "Keep critical infrastructure running, and field crews safe and informed.", ["operations-excellence", "security-operations"]),
    ("Public Sector", "Offer citizen and employee services that are simple to use and cost less to run.", ["technology-experience", "employee-experience"]),
    ("Retail and Consumer Goods", "Keep stores, sites and supply chains trading through seasonal peaks.", ["operations-excellence", "customer-experience"]),
    ("Telco, Media and Technology", "Run order-to-assurance on one platform, from quote to network operations.", ["customer-experience", "operations-excellence"]),
    ("Travel, Transport and Logistics", "Handle disruption faster across operations, crews and customers.", ["operations-excellence", "customer-experience"]),
]

DELIVERY = [
    ("Advise", "Assess where you are, define the value case and agree a roadmap."),
    ("Implement", "Design, configure, integrate and test, in releases your teams can absorb."),
    ("Run", "Operate, support and upgrade the platform as a managed service."),
    ("Adopt", "Train people, measure usage and benefits, and keep improving."),
]

REPORT = "NTT DATA ServiceNow Insights and Vision Report 2026/27"
COUNTRIES = ["United Kingdom", "Germany", "Netherlands", "Belgium", "Denmark", "United States", "Japan", "Other"]


# --------------------------------------------------------------------------
# Components
# --------------------------------------------------------------------------
def note(text):
    return f'<span class="note">Note: {text}</span>'


def crumbs(items):
    lis = "".join(
        f'<li><a href="#/{route}">{label}</a></li>' if route is not None else f'<li aria-current="page">{label}</li>'
        for label, route in items
    )
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{lis}</ol></nav>'


def cta_dark(primary=("Talk to an expert", "contact"), secondary=("Book a value workshop", "workshop")):
    out = f'<a class="btn btn-sun arrow" href="#/{primary[1]}">{primary[0]}</a>'
    if secondary:
        out += f'<a class="btn btn-ghost" href="#/{secondary[1]}">{secondary[0]}</a>'
    return f'<div class="hero-cta">{out}</div>'


def phero(crumb, h1, lede, kicker="", ctas="", aside="", c="var(--sky)", cls="", after_h1="", extra=""):
    grid = "phero-grid" if aside else "phero-grid solo"
    return f'''<section class="phero {cls}" style="--c:{c}">
  <div class="wrap">
    {crumbs(crumb)}
    <div class="{grid}">
      <div>
        {kicker}
        <h1 tabindex="-1">{h1}</h1>
        {after_h1}
        <p class="phero-lede">{lede}</p>
        {ctas}
        {extra}
      </div>
      {aside}
    </div>
  </div>
</section>'''


def tag(theme):
    t = THEMES[theme]
    return f'<span class="tag" style="--c:{t["var"]}">{t["name"]}</span>'


def card(s):
    t = THEMES[s["theme"]]
    chips = "".join(f"<li>{c}</li>" for c in s["chips"])
    return f'''<article class="card" data-theme="{s["theme"]}" style="--c:{t["var"]}">
        {tag(s["theme"])}
        <h3><a href="#/portfolio/{s["slug"]}">{s["title"]}</a></h3>
        <p>{s["summary"]}</p>
        <ul>{chips}</ul>
      </article>'''


def card_grid(solutions, filters=False):
    cards = "\n      ".join(card(s) for s in solutions)
    if not filters:
        return f'<div class="cards">\n      {cards}\n    </div>'
    buttons = '<button type="button" data-filter="all" aria-pressed="true">All solutions</button>' + "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="false" style="--c:{THEMES[k]["var"]}">{THEMES[k]["name"]}</button>'
        for k in ORDER
    )
    return f'''<div class="filter-scope">
    <div class="filters" role="group" aria-label="Filter solutions by theme">{buttons}</div>
    <div class="cards" aria-live="polite">
      {cards}
    </div>
    </div>'''


def story_cards(stories, flush=False):
    items = "".join(
        f'''<article class="story" style="--c:{s["c"]}">
        <div class="story-img"><span>{s["industry"]}</span></div>
        <div class="story-body">
          <h3><a href="#/customer-stories/{s["slug"]}">{s["title"]}</a></h3>
          <span class="link-arrow" aria-hidden="true">Read the story</span>
        </div>
      </article>'''
        for s in stories
    )
    return f'<div class="stories{" flush" if flush else ""}">{items}</div>'


def delivery(intro="The same four stages apply to every solution in the portfolio, so you can start small and add to it."):
    steps = "".join(f"<li><h3>{n}</h3><p>{d}</p></li>" for n, d in DELIVERY)
    return f'''<section class="section delivery">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker"><span class="now-dot" aria-hidden="true"></span>Delivered by NTT DATA</p>
        <h2>From first idea to a platform your people use.</h2>
      </div>
      <p>{intro}</p>
    </div>
    <ol class="track">{steps}</ol>
  </div>
</section>'''


# Official brand assets, supplied by the client side (files in assets/).
LOGO_SRC = "assets/ntt-data-logo.png"
BADGE_SRC = "assets/servicenow-global-elite-partner.webp"


def logo_img(alt=""):
    return f'<img class="brand-logo" src="{LOGO_SRC}" alt="{alt}" width="1313" height="269">'


def badge_img(cls="badge-img", alt="ServiceNow Global Elite Partner"):
    return f'<img class="{cls}" src="{BADGE_SRC}" alt="{alt}" width="600" height="600">'


PROOF_BADGE = f'''<div class="proof-badge">
        {badge_img()}
        <p>The highest segment in the ServiceNow Partner Program, held for consulting, implementation and resale.</p>
      </div>'''


def proof_card(show_notes=False):
    notes = ""
    if show_notes:
        notes = f'<div class="proof-note">{note("tier and figures as on the homepage. Confirm with the client.")}</div>'
    return f'''<div class="proof-card">
      {PROOF_BADGE}
      <div class="stat"><b>500+</b><span>active ServiceNow clients</span></div>
      <div class="stat"><b>1,400+</b><span>ServiceNow practitioners</span></div>
      <div class="stat"><b>50</b><span>countries serviced</span></div>
    </div>{notes}'''


def proof_section():
    return f'''<section class="section tight">
  <div class="wrap">
    {proof_card()}
    <p class="after-link"><a class="link-arrow" href="#/why-ntt-data">What Global Elite partnership means for you</a></p>
  </div>
</section>'''


def cta_band(title, text, primary=("Talk to an expert", "contact"), secondary=("Book a value workshop", "workshop"), wrap_section=True, extra=""):
    sec = f'<a class="btn btn-ghost" href="#/{secondary[1]}">{secondary[0]}</a>' if secondary else ""
    band = f'''<div class="band">
      <div>
        <h3>{title}</h3>
        <p>{text}</p>
        {extra}
      </div>
      <div class="band-cta"><a class="btn btn-sun arrow" href="#/{primary[1]}">{primary[0]}</a>{sec}</div>
    </div>'''
    if not wrap_section:
        return band
    return f'<section class="section tight"><div class="wrap">{band}</div></section>'


def report_band():
    return f'''<section class="section tight mist">
  <div class="wrap">
    <div class="band report">
      <div class="cover" aria-hidden="true"><b>NTT DATA</b><span>ServiceNow Insights and Vision Report 2026/27</span></div>
      <div>
        <p class="kicker">Insights</p>
        <h3>See where ServiceNow customers are investing next.</h3>
        <p>The {REPORT} sets out the priorities shaping platform roadmaps this year.</p>
      </div>
      <div class="band-cta"><a class="btn btn-sun arrow" href="#/insights/insights-and-vision-report">Get the report</a></div>
    </div>
  </div>
</section>'''


def interest_options(selected=""):
    opts = ["The whole ServiceNow portfolio"] + [f'{THEMES[k]["name"]}: {THEMES[k]["short"].lower()}' for k in ORDER] + [s["title"] for s in SOLUTIONS] + ["ServiceNow alongside SAP"]
    return "".join(f'<option{" selected" if o == selected else ""}>{o}</option>' for o in opts)


def form(prefix, title, intro, submit, thanks="", next_route="", flat=False, message=False, extra="", note_text=""):
    def text(fid, label, name, typ, auto, err, full=False):
        return f'''<div class="field{" full" if full else ""}">
            <label for="{prefix}-{fid}">{label}</label>
            <input id="{prefix}-{fid}" name="{name}" type="{typ}" autocomplete="{auto}" required data-err="{err}">
            <span class="err" id="{prefix}-{fid}-err" role="alert"></span>
          </div>'''
    countries = "".join(f"<option>{c}</option>" for c in COUNTRIES)
    msg = ""
    if message:
        msg = f'''<div class="field full">
            <label for="{prefix}-message">What would you like to achieve? (optional)</label>
            <textarea id="{prefix}-message" name="message"></textarea>
          </div>'''
    nxt = f' data-next="{next_route}"' if next_route else ""
    n = note_text or "form shown for layout. In build it becomes a HubSpot form using the client's fields, lists and privacy wording."
    return f'''<div class="form{" flat" if flat else ""}">
      <form data-form="{prefix}"{nxt} data-thanks="{thanks}" novalidate>
        <h3>{title}</h3>
        <p>{intro}</p>
        <div class="fields">
          {text("firstName", "First name", "firstname", "text", "given-name", "Enter your first name.")}
          {text("lastName", "Last name", "lastname", "text", "family-name", "Enter your last name.")}
          {text("email", "Work email", "email", "email", "email", "Enter a work email address, like name@company.com.", True)}
          {text("company", "Company", "company", "text", "organization", "Enter your company name.")}
          <div class="field">
            <label for="{prefix}-country">Country</label>
            <select id="{prefix}-country" name="country" autocomplete="country-name">{countries}</select>
          </div>
          <div class="field full">
            <label for="{prefix}-interest">I am most interested in</label>
            <select id="{prefix}-interest" name="interest">{interest_options()}</select>
          </div>
          {extra}
          {msg}
          <label class="consent" for="{prefix}-consent">
            <input id="{prefix}-consent" name="consent" type="checkbox">
            <span>I would like to hear from NTT DATA Business Solutions about ServiceNow services and events. You can unsubscribe at any time.</span>
          </label>
        </div>
        <button class="btn btn-primary arrow" type="submit">{submit}</button>
        {note(n)}
      </form>
    </div>'''


def view(route, title, template, section, body, hidden=True):
    h = " hidden" if hidden else ""
    return f'''
<!-- ======================== {route} ======================== -->
<div class="view" data-route="{route}" data-title="{title} | NTT DATA ServiceNow site mock" data-template="{template}" data-section="{section}"{h}>
{body}
</div>'''


PANELS = {k: read(f"panel-{k}.html") for k in ORDER}


def panel(theme):
    return f'''<div class="pillar-visual" style="--c:{THEMES[theme]["var"]}">
      {PANELS[theme]}
    </div>'''


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def page_home():
    h = read("home.html")
    for k in ORDER:
        h = h.replace(f"<!--PANEL:{k}-->", PANELS[k])
    h = h.replace("<!--HERO-BADGE-->", f'''<a class="hero-partner" href="#/why-ntt-data">
        {badge_img("hero-badge")}
        <span class="hp-text">
          <span class="hp-kicker">ServiceNow Partner Program</span>
          <span class="hp-title">The top tier of ServiceNow partnership</span>
          <span class="hp-link">What it means for you</span>
        </span>
      </a>''')
    h = h.replace("<!--PROOF-BADGE-->", PROOF_BADGE)
    h = h.replace("<!--PORTFOLIO-GRID-->", card_grid(SOLUTIONS, filters=True))
    h = h.replace("<!--STORIES-->", story_cards(STORIES))
    h = h.replace("<!--REPORT-FORM-->", form("home", "Get the report", "Tell us where to send it. It takes less than a minute.", "Send me the report", next_route="insights/thank-you"))
    assert "<!--" not in h.replace("<!-- =", ""), "unreplaced token in home"
    return view("home", "Home", "Homepage", "", h, hidden=False)


def page_theme(key):
    t = THEMES[key]
    i = ORDER.index(key)
    prev_k, next_k = ORDER[i - 1], ORDER[(i + 1) % 3]
    rows = "".join(
        f'<li><span class="from"><span class="vh">Today</span>{a}</span><span class="arr" aria-hidden="true">&rarr;</span><span class="to"><span><span class="vh">With ServiceNow</span>{b}</span></span></li>'
        for a, b in t["fromto"]
    )
    sols = [s for s in SOLUTIONS if s["theme"] == key]
    hero = phero(
        [("Home", ""), (t["name"], None)],
        f'{t["name"]}<i>.</i>', t["lede"], c=t["var"], cls="theme",
        after_h1=f'<p class="phero-promise">{t["promise"]}</p>',
        ctas=cta_dark(),
        aside=f'<div>{panel(key)}<p class="visual-note">{note("illustrative UI drawn for the mock. Not a product screenshot.")}</p></div>',
    )
    body = f'''{hero}
<section class="section" style="--c:{t["var"]}">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">What changes</p>
        <h2>What it looks like when you are {t["name"].lower()}.</h2>
      </div>
      <p>Four shifts we see most often when clients put ServiceNow at the centre of how work gets done.</p>
    </div>
    <div class="fromto-head" aria-hidden="true"><span>Today</span><span>With ServiceNow</span></div>
    <ul class="fromto">{rows}</ul>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Solutions</p>
        <h2>Three ways we make you {t["name"].lower()}.</h2>
      </div>
      <p>Each solution area brings together the ServiceNow products and NTT DATA services you need. Most clients start with one and add the others.</p>
    </div>
    {card_grid(sols)}
    <p class="after-link"><a class="link-arrow" href="#/portfolio">See the whole portfolio</a></p>
  </div>
</section>
{delivery()}
{proof_section()}
{report_band()}
<nav class="wrap pager" aria-label="Other themes">
  <a href="#/{prev_k}" style="--c:{THEMES[prev_k]["var"]}"><small>Previous theme</small><span>{THEMES[prev_k]["name"]}<i>.</i></span></a>
  <a href="#/{next_k}" style="--c:{THEMES[next_k]["var"]}"><small>Next theme</small><span>{THEMES[next_k]["name"]}<i>.</i></span></a>
</nav>'''
    return view(key, t["name"], "Theme page", key, body)


def page_portfolio():
    hero = phero(
        [("Home", ""), ("Portfolio", None)],
        "Every ServiceNow workflow, from one global team.",
        "Nine solution areas cover the whole ServiceNow platform. Each one maps to an outcome: agile, resilient or trusted.",
        kicker='<p class="kicker" style="color:var(--sun)">The global portfolio</p>',
        ctas=cta_dark(("Book a value workshop", "workshop"), ("Talk to an expert", "contact")),
    )
    sap = cta_band(
        "ServiceNow alongside SAP",
        "Most of our clients run their business on SAP. We connect ServiceNow workflows to your SAP landscape, so finance, supply chain and service teams work from the same data.",
        primary=("See how they fit together", "portfolio/servicenow-and-sap"), secondary=None, wrap_section=False,
    )
    body = f'''{hero}
<section class="section portfolio">
  <div class="wrap">
    {card_grid(SOLUTIONS, filters=True)}
    {sap}
  </div>
</section>
{delivery()}
{cta_band("Not sure where to start?", "A value workshop finds where ServiceNow will pay back first for your organisation, and leaves you with a one-page roadmap.", primary=("Book a value workshop", "workshop"), secondary=("Talk to an expert", "contact"))}'''
    return view("portfolio", "Portfolio", "Portfolio index", "portfolio", body)


def glance_solution(s):
    t = THEMES[s["theme"]]
    label = "Products" if s["head"] is PRODUCT_HEAD else "Includes"
    chips = "".join(f'<span class="chip">{c}</span>' for c in s["chips"])
    return f'''<div class="glance">
        <p class="glance-title"><span class="now-dot" aria-hidden="true"></span>At a glance</p>
        <dl>
          <div class="row"><dt>Theme</dt><dd><a href="#/{s["theme"]}">{t["name"]}</a>: {t["short"].lower()}</dd></div>
          <div class="row"><dt>{label}</dt><dd><div class="chips">{chips}</div></dd></div>
          <div class="row"><dt>Delivered as</dt><dd>Advise, implement, run and adopt</dd></div>
          <div class="row"><dt>First step</dt><dd><a href="#/workshop">A value workshop</a></dd></div>
        </dl>
      </div>'''


def page_solution(s):
    t = THEMES[s["theme"]]
    head = s["head"]
    outcomes = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in s["outcomes"])
    rows = "".join(
        f'<div class="prow"><h3>{a}</h3><p><span class="lbl">{head[2]}</span>{b}</p><p><span class="lbl">{head[3]}</span>{c}</p></div>'
        for a, b, c in s["rows"]
    )
    related = [x for x in SOLUTIONS if x["theme"] == s["theme"] and x is not s] + [SOL[s["also"]]]
    hero = phero(
        [("Home", ""), ("Portfolio", "portfolio"), (s["title"], None)],
        s["title"], s["lede"], kicker=tag(s["theme"]), c=t["var"],
        ctas=cta_dark(), aside=glance_solution(s),
    )
    body = f'''{hero}
<section class="section" style="--c:{t["var"]}">
  <div class="wrap">
    <div class="section-head single">
      <div>
        <p class="kicker">Outcomes</p>
        <h2>What {s["title"]} delivers.</h2>
      </div>
    </div>
    <ul class="outcomes">{outcomes}</ul>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head single">
      <div>
        <p class="kicker">On the platform</p>
        <h2>{head[0]}.</h2>
      </div>
    </div>
    <div class="ptable">
      <div class="prow phead" aria-hidden="true"><span>{head[1]}</span><span>{head[2]}</span><span>{head[3]}</span></div>
      {rows}
    </div>
  </div>
</section>
{delivery()}
<section class="section portfolio">
  <div class="wrap">
    <div class="section-head single">
      <div>
        <p class="kicker">Related solutions</p>
        <h2>Often delivered together.</h2>
      </div>
    </div>
    {card_grid(related)}
  </div>
</section>
{cta_band(f"Talk to us about {s['title']}.", "Tell us what you are trying to achieve and we will put you in touch with the right specialist for your industry and region.")}'''
    return view(f'portfolio/{s["slug"]}', s["title"], "Solution page", "portfolio", body)


def page_sap():
    links = [
        ("SAP S/4HANA", "Finance and procurement workflows"),
        ("SAP SuccessFactors", "HR Service Delivery"),
        ("SAP Ariba", "Sourcing and supplier requests"),
        ("SAP Cloud ALM", "IT Service Management and change"),
    ]
    rows = "".join(f'<div class="row"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in links)
    aside = f'''<div><div class="glance">
        <p class="glance-title"><span class="now-dot" aria-hidden="true"></span>Where they connect</p>
        <dl>{rows}</dl>
      </div><p class="visual-note" style="margin-top:14px">{note("proposed page. Integration points and claims to be confirmed by the client's SAP and ServiceNow practices.")}</p></div>'''
    hero = phero(
        [("Home", ""), ("Portfolio", "portfolio"), ("ServiceNow alongside SAP", None)],
        "ServiceNow alongside SAP",
        "Your business runs on SAP. Your work flows through ServiceNow. We connect the two, so finance, supply chain and service teams work from the same data.",
        kicker='<span class="tag" style="--c:var(--sky)">For SAP customers</span>',
        ctas=cta_dark(), aside=aside,
    )
    outcomes = [
        ("Keep the core clean", "Approvals, exceptions and service requests run as ServiceNow workflows, so custom code stays out of your SAP core."),
        ("One front door for SAP services", "Employees raise HR, finance and procurement requests in one portal. ServiceNow completes the transaction in SAP."),
        ("A steadier S/4HANA journey", "Incidents, changes and testing for your migration are managed in the same place as the rest of IT."),
    ]
    out = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in outcomes)
    body = f'''{hero}
<section class="section" style="--c:var(--sky)">
  <div class="wrap">
    <div class="section-head single">
      <div>
        <p class="kicker">Outcomes</p>
        <h2>What you gain when the two platforms work as one.</h2>
      </div>
    </div>
    <ul class="outcomes">{out}</ul>
  </div>
</section>
<section class="section mist">
  <div class="wrap two-col">
    <div>
      <p class="kicker">Why one partner</p>
      <h2>One team that knows both platforms.</h2>
    </div>
    <div>
      <p class="lead" style="margin-top:0">NTT DATA Business Solutions has built its business on SAP. Our ServiceNow practice works alongside those SAP teams, so integration decisions are made by people who understand both sides.</p>
      <ul class="plain" style="margin-top:26px">
        <li>SAP process knowledge across finance, supply chain and HR</li>
        <li>ServiceNow Global Elite Partner for consulting, implementation and resale</li>
        <li>One contract, one delivery team and one support model</li>
      </ul>
    </div>
  </div>
</section>
{delivery("We use the same four stages for SAP-connected work as for the rest of the portfolio.")}
{cta_band("Running SAP and ServiceNow side by side?", "Tell us about your landscape and we will show you where connecting them pays back first.")}'''
    return view("portfolio/servicenow-and-sap", "ServiceNow alongside SAP", "Feature page", "portfolio", body)


def page_why():
    ladder = '''<div><div class="ladder-card">
        <div class="ladder-head">
          ''' + badge_img() + '''
          <div>
            <p class="glance-title">ServiceNow partner segments</p>
            <p class="ladder-cap">NTT DATA sits in the top segment.</p>
          </div>
        </div>
        <ol class="ladder" aria-label="ServiceNow partner segments, lowest to highest">
          <li style="--i:1">Registered</li><li style="--i:2">Select</li><li style="--i:3">Premier</li><li style="--i:4">Elite</li><li style="--i:5" class="top">Global Elite</li>
        </ol>
      </div><p class="visual-note" style="margin-top:14px">''' + note("tier claim and segment names as on the homepage. Check against the current ServiceNow Partner Program guide.") + "</p></div>"
    hero = phero(
        [("Home", ""), ("Why NTT DATA", None)],
        "Global <em>Elite</em>. The top tier of ServiceNow partnership.",
        "ServiceNow groups its partners into five segments. Global Elite is the highest, reserved for partners with proven scale, certified skills and customer results in every region.",
        kicker='<p class="kicker" style="color:var(--now-green)"><span class="now-dot" aria-hidden="true"></span>Why NTT DATA</p>',
        ctas=cta_dark(), aside=ladder, c="var(--now-green)",
    )
    awards = [
        ("2026", "ServiceNow Partner Award: EMEA Service Provider", "ServiceNow"),
        ("2026", "ServiceNow Partner Award: Consulting and Implementation Star", "ServiceNow, Japan"),
        ("2026", "ServiceNow Partner Award: IT", "ServiceNow, Japan"),
        ("2026", "ServiceNow Partner Award: Transformation", "ServiceNow, Japan"),
        ("2026", "ServiceNow Partner Award: Service Provider Rising Star", "ServiceNow, Japan"),
        ("2025", "Named a strategic AI delivery partner", "ServiceNow, 5 November 2025"),
    ]
    aw = "".join(f'<li><span class="yr">{y}</span><div><b>{a}</b><span>{b}</span></div></li>' for y, a, b in awards)
    body = f'''{hero}
<section class="section tight">
  <div class="wrap">
    <div class="stats-row">
      <div class="stat"><b>500+</b><span>active ServiceNow clients</span></div>
      <div class="stat"><b>1,400+</b><span>ServiceNow practitioners</span></div>
      <div class="stat"><b>50</b><span>countries serviced</span></div>
      <div class="stat"><b>5</b><span>ServiceNow partner awards in 2026</span></div>
    </div>
    <div class="proof-note">{note("figures and awards are from nttdata.com (group level, Dec 2026). Confirm what Business Solutions wants to use.")}</div>
  </div>
</section>
<section class="section elite">
  <div class="wrap elite-grid">
    <div>
      <p class="kicker"><span class="now-dot" aria-hidden="true"></span>What it means for you</p>
      <h2 style="font-size:clamp(34px,4vw,52px)">A partnership that goes beyond certification.</h2>
      <p class="elite-lede">ServiceNow and NTT DATA build, sell and deliver AI-powered solutions together, and NTT DATA runs them in its own business first.</p>
    </div>
    <ul class="points">
      <li><h3>Strategic AI delivery partner</h3><p>In November 2025 ServiceNow named NTT DATA a strategic AI delivery partner, in a multi-year initiative across industries and regions.</p></li>
      <li><h3>We run on ServiceNow ourselves</h3><p>NTT DATA is scaling the ServiceNow AI Platform across its own global operations as a lighthouse customer. What we recommend, we use.</p></li>
      <li><h3>Solutions built together</h3><p>ServiceNow and NTT DATA co-develop and co-sell AI-powered solutions, and work together on new AI deployment models.</p></li>
      <li><h3>One team in 50 countries</h3><p>More than 1,400 ServiceNow practitioners deliver the same methods and quality wherever you operate.</p>{note("facts in this column are from nttdata.com and the 5 Nov 2025 press release. Client to approve for use.")}</li>
    </ul>
  </div>
</section>
<section class="section">
  <div class="wrap two-col">
    <div>
      <p class="kicker">Recognition</p>
      <h2>Recognised by ServiceNow.</h2>
      <p class="lead">The awards and designations NTT DATA has received from ServiceNow in the past two years.</p>
    </div>
    <ul class="awards">{aw}</ul>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Part of NTT DATA</p>
        <h2>The scale of a global technology group behind every project.</h2>
      </div>
      <p>NTT DATA Business Solutions is part of NTT DATA, one of the world's largest technology services companies.</p>
    </div>
    <div class="stats-row">
      <div class="stat"><b>$30bn+</b><span>business and technology services group</span></div>
      <div class="stat"><b>75%</b><span>of the Fortune Global 100 served</span></div>
      <div class="stat"><b>70+</b><span>countries with NTT DATA experts</span></div>
      <div class="stat"><b>$3bn+</b><span>invested in R&amp;D each year</span></div>
    </div>
    <div class="proof-note">{note("group figures from NTT DATA's November 2025 press release boilerplate. Use the current boilerplate at build.")}</div>
  </div>
</section>
{delivery()}
{cta_band("See what a Global Elite Partner can do for you.", "Start with a conversation about your goals, or book a value workshop to build your roadmap.")}'''
    return view("why-ntt-data", "Why NTT DATA", "Partner page", "why", body)


def page_industries():
    items = ""
    for name, line, rel in INDUSTRIES:
        links = "".join(f'<a href="#/portfolio/{r}">{SOL[r]["title"]}</a>' for r in rel)
        items += f'<li><h3>{name}</h3><p>{line}</p><div class="rel">{links}</div></li>'
    hero = phero(
        [("Home", ""), ("Industries", None)],
        "Built for how your industry works.",
        "We combine ServiceNow platform knowledge with experience in your sector, so the platform reflects your regulations, your processes and your customers.",
        kicker='<p class="kicker" style="color:var(--sun)">Industries</p>',
        ctas=cta_dark(),
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    <ul class="ind-list">{items}</ul>
    <p style="margin-top:22px">{note("industry list follows nttdata.com. One-line descriptions are draft copy for the client to confirm.")}</p>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Customer stories</p>
        <h2>Results in organisations like yours.</h2>
      </div>
      <p>See how NTT DATA clients in life sciences, the public sector and energy use ServiceNow.</p>
    </div>
    {story_cards(STORIES, flush=True)}
    <p class="after-link"><a class="link-arrow" href="#/customer-stories">All customer stories</a></p>
  </div>
</section>
{cta_band("Talk to a specialist in your industry.", "We will match you with someone who has delivered ServiceNow in your sector.")}'''
    return view("industries", "Industries", "Industries page", "industries", body)


def page_stories():
    hero = phero(
        [("Home", ""), ("Customer stories", None)],
        "Customer stories",
        "How organisations use ServiceNow with NTT DATA to become more agile, resilient and trusted.",
        kicker='<p class="kicker" style="color:var(--sun)">Proof</p>',
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    {story_cards(STORIES, flush=True)}
    <div class="stories-note">
      {note("story titles are published on nttdata.com. Client to confirm which references are approved for this site.")}
      {note("coloured panels mark where photography from the NTT DATA brand library will go.")}
    </div>
  </div>
</section>
{proof_section()}
{cta_band("Want results like these?", "Tell us what you are trying to achieve and we will show you how similar organisations approached it.")}'''
    return view("customer-stories", "Customer stories", "Story index", "", body)


def page_story(s):
    prods = "".join(f"<li>{p}</li>" for p in s["products"]) or "<li>To be confirmed</li>"
    rel = "".join(f'<a href="#/portfolio/{r}">{SOL[r]["title"]}</a>' for r in s["related"])
    hero = phero(
        [("Home", ""), ("Customer stories", "customer-stories"), (s["industry"], None)],
        s["title"], s["fact"], c=s["c"],
        kicker=f'<span class="tag" style="--c:{s["c"]}">{s["industry"]}</span>',
        extra=note("summary line is from the nttdata.com listing. Full story copy comes from the approved case study."),
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap story-layout">
    <div>
      <div class="story-sec">
        <h2>The challenge</h2>
        <div class="ph"><b>Copy to come</b>Two or three sentences on the situation before the project: what was slow, risky or costly, and why it mattered to the business.</div>
      </div>
      <div class="story-sec">
        <h2>What we did</h2>
        <div class="ph"><b>Copy to come</b>The ServiceNow products deployed, how NTT DATA delivered them and how long it took. One paragraph, plus up to three bullet points.</div>
      </div>
      <div class="story-sec">
        <h2>The results</h2>
        <div class="results">
          <div class="ph"><b>Result one</b>Headline figure and what it measures.</div>
          <div class="ph"><b>Result two</b>Headline figure and what it measures.</div>
          <div class="ph"><b>Result three</b>Headline figure and what it measures.</div>
        </div>
      </div>
      <div class="story-sec">
        <div class="ph"><b>Customer quote</b>One or two sentences from a named sponsor, with their job title, approved for external use.</div>
      </div>
    </div>
    <aside class="facts" aria-label="Story details">
      <dl>
        <div class="row"><dt>Industry</dt><dd>{s["industry"]}</dd></div>
        <div class="row"><dt>ServiceNow products</dt><dd><ul>{prods}</ul></dd></div>
        <div class="row"><dt>Related solutions</dt><dd><div class="rel" style="flex-direction:column;gap:6px">{rel}</div></dd></div>
      </dl>
    </aside>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head single"><div><p class="kicker">More stories</p><h2>Other organisations we work with.</h2></div></div>
    {story_cards([x for x in STORIES if x is not s], flush=True)}
  </div>
</section>
{cta_band("Want results like these?", "Tell us what you are trying to achieve and we will show you how similar organisations approached it.")}'''
    return view(f'customer-stories/{s["slug"]}', s["title"], "Story page", "", body)


def page_insights():
    hero = phero(
        [("Home", ""), ("Insights", None)],
        "Insights",
        "Research and practical guidance on getting more from ServiceNow, from the people who deliver it every day.",
        kicker='<p class="kicker" style="color:var(--sun)">Reports and guides</p>',
    )
    slots = "".join(
        f'''<article class="res slot" style="--c:{THEMES[k]["var"]}">
        <span class="type">{THEMES[k]["name"]} · Content slot</span>
        <h3>Guide, webinar or checklist on being {THEMES[k]["name"].lower()}</h3>
        <p>Gated asset to be supplied by the client by 14 December, as set out in the statement of work.</p>
      </article>'''
        for k in ORDER
    )
    body = f'''{hero}
<section class="section tight">
  <div class="wrap">
    <div class="band report">
      <div class="cover" aria-hidden="true"><b>NTT DATA</b><span>ServiceNow Insights and Vision Report 2026/27</span></div>
      <div>
        <p class="kicker">Featured report</p>
        <h3>{REPORT}</h3>
        <p>See where ServiceNow customers are investing next, and what that means for your roadmap.</p>
      </div>
      <div class="band-cta"><a class="btn btn-sun arrow" href="#/insights/insights-and-vision-report">Get the report</a></div>
    </div>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head single"><div><p class="kicker">Library</p><h2>More to read.</h2></div></div>
    <div class="res-grid">
      <article class="res">
        <span class="type">Report · 2025 edition</span>
        <h3>2025 ServiceNow Insight and Vision Report</h3>
        <p>Last year's edition, available without a form.</p>
        <button type="button" class="link-arrow" data-mock="Mock: on the live site this opens the 2025 report PDF.">Read the report</button>
      </article>
      <article class="res">
        <span class="type">Report · 2024 edition</span>
        <h3>2024 ServiceNow Insight and Vision Report</h3>
        <p>The 2024 edition, available without a form.</p>
        <button type="button" class="link-arrow" data-mock="Mock: on the live site this opens the 2024 report PDF.">Read the report</button>
      </article>
      <article class="res">
        <span class="type">News · November 2025</span>
        <h3>ServiceNow and NTT DATA expand their strategic partnership</h3>
        <p>What the multi-year AI delivery partnership means for clients.</p>
        <a class="link-arrow" href="#/why-ntt-data">Read more</a>
      </article>
      {slots}
    </div>
    <p style="margin-top:22px">{note("report titles are real (nttdata.com). Whether older editions are ungated is our suggestion. Dashed cards are empty slots for client assets.")}</p>
  </div>
</section>
{cta_band("Prefer to talk it through?", "Our ServiceNow advisers can walk you through the findings and what they mean for your organisation.")}'''
    return view("insights", "Insights", "Insights hub", "insights", body)


def page_report():
    f = form("report", "Get the report", "Tell us where to send it. It takes less than a minute.", "Send me the report", next_route="insights/thank-you")
    body = f'''<div class="landing">
<section class="gated">
  <div class="wrap">
    {crumbs([("Home", ""), ("Insights", "insights"), ("Insights and Vision Report 2026/27", None)])}
    <div class="gated-grid">
      <div>
        <p class="kicker">Report</p>
        <h1 tabindex="-1" style="color:#fff;font-size:clamp(36px,4.4vw,58px);line-height:1.06">See where ServiceNow customers are investing next.</h1>
        <p class="gated-lede">The {REPORT} sets out the priorities shaping platform roadmaps this year.</p>
        <div class="report">
          <div class="cover" aria-hidden="true"><b>NTT DATA</b><span>ServiceNow Insights and Vision Report 2026/27</span></div>
          <ul class="inside">
            <li>How leaders are scaling AI agents safely</li>
            <li>Where automation is paying back fastest</li>
            <li>What to prioritise in your next roadmap</li>
          </ul>
        </div>
        {note("report title is real (nttdata.com). The three bullets are placeholder copy until we have the report.")}
      </div>
      {f}
    </div>
  </div>
</section>
</div>
{proof_section()}'''
    return view("insights/insights-and-vision-report", "Insights and Vision Report 2026/27", "Gated landing page", "insights", body)


def page_thanks():
    nexts = [
        ("Workshop", "Turn the findings into your own roadmap", "A value workshop finds where ServiceNow will pay back first for you.", "Book a value workshop", "workshop"),
        ("Portfolio", "See the solutions behind the report", "Nine solution areas, grouped by the outcome you need.", "Explore the portfolio", "portfolio"),
        ("Contact", "Talk the findings through", "Our advisers can walk you through what the report means for your organisation.", "Talk to an expert", "contact"),
    ]
    cards = "".join(
        f'<article class="res"><span class="type">{a}</span><h3>{b}</h3><p>{c}</p><a class="link-arrow" href="#/{e}">{d}</a></article>'
        for a, b, c, d, e in nexts
    )
    hero = phero(
        [("Home", ""), ("Insights", "insights"), ("Thank you", None)],
        "Your report is ready.",
        f"Thank you. We have also emailed you a link to the {REPORT}.",
        kicker='<p class="kicker" style="color:var(--now-green)"><span class="now-dot" aria-hidden="true"></span>Thank you</p>',
        ctas='<div class="dl-row"><button type="button" class="btn btn-sun arrow" data-mock="Mock: on the live site this downloads the report PDF from HubSpot.">Download the report</button></div>',
        extra=note("thank-you page shown after either report form. The email and download are handled by HubSpot at build."),
        c="var(--now-green)",
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    <div class="section-head single"><div><p class="kicker">Next steps</p><h2>While you are here.</h2></div></div>
    <div class="next-grid">{cards}</div>
  </div>
</section>'''
    return view("insights/thank-you", "Thank you", "Thank-you page", "insights", body)


def mini_badge():
    return f'''<div class="mini-badge">
        {badge_img()}
        <span>500+ active clients, 1,400+ practitioners, 50 countries.</span>
      </div>'''


def page_contact():
    hero = phero(
        [("Home", ""), ("Contact", None)],
        "Talk to a ServiceNow expert.",
        "Tell us what you are trying to achieve. We will put you in touch with the right specialist for your industry and region.",
        kicker='<p class="kicker" style="color:var(--sun)">Contact</p>',
    )
    f = form("contact", "How can we help?", "A few details so the right person gets back to you.", "Send my enquiry",
             thanks="On the live site a ServiceNow specialist would now be in touch.", flat=True, message=True)
    body = f'''{hero}
<section class="section">
  <div class="wrap split">
    {f}
    <div class="side">
      <h2>What happens next</h2>
      <ol class="nexts">
        <li><div><b>We match you with a specialist</b><span>Someone who knows your industry and the solution you asked about.</span></div></li>
        <li><div><b>A first conversation</b><span>We listen to your goals and where you are with ServiceNow today.</span></div></li>
        <li><div><b>A suggested next step</b><span>Often a value workshop, sometimes a demo or a reference call.</span></div></li>
      </ol>
      {mini_badge()}
    </div>
  </div>
</section>'''
    return view("contact", "Contact", "Contact page", "", body)


def page_workshop():
    agenda = [
        ("Where you are today", "Your current platform, processes and pain points."),
        ("Where the value is", "Opportunities scored by benefit and effort across the three themes."),
        ("What to do first", "A shortlist of quick wins and one flagship initiative."),
        ("Your roadmap", "A one-page plan you can take to your leadership team."),
    ]
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in agenda)
    extra = '''<div class="field full">
            <label for="workshop-format">Preferred format</label>
            <select id="workshop-format" name="format"><option>In person</option><option>Remote</option><option>No preference</option></select>
          </div>'''
    f = form("workshop", "Request a workshop", "We will come back to you with dates.", "Request my workshop",
             thanks="On the live site our team would now contact you to agree a date.", flat=True, extra=extra)
    hero = phero(
        [("Home", ""), ("Value workshop", None)],
        "Find where ServiceNow pays back first.",
        "The ServiceNow value workshop is a working session with our advisers. You leave with a prioritised list of opportunities and a one-page roadmap.",
        kicker='<p class="kicker" style="color:var(--sun)">ServiceNow value workshop</p>',
        ctas='<div class="hero-cta"><a class="btn btn-sun arrow" href="#/workshop:workshop-form">Request a workshop</a></div>',
        extra=note("proposed offer. Format, length and any cost to be agreed with the client."),
    )
    body = f'''{hero}
<section class="section delivery">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker"><span class="now-dot" aria-hidden="true"></span>What we cover</p>
        <h2>Four steps, one working session.</h2>
      </div>
      <p>We prepare with a short questionnaire, so the time together goes on decisions.</p>
    </div>
    <ol class="track">{steps}</ol>
  </div>
</section>
<section class="section" id="workshop-form">
  <div class="wrap split">
    <div class="side">
      <h2>Who should join</h2>
      <ul class="plain">
        <li>Your ServiceNow platform owner or IT leadership</li>
        <li>Process owners from HR, customer service or operations</li>
        <li>Risk, security or compliance leads</li>
        <li>A business sponsor who can act on the outcome</li>
      </ul>
      <h2 style="margin-top:44px">What you leave with</h2>
      <ul class="plain">
        <li>A prioritised list of opportunities</li>
        <li>An indicative business case for the first initiative</li>
        <li>A one-page roadmap for the next 12 months</li>
      </ul>
      {mini_badge()}
    </div>
    {f}
  </div>
</section>'''
    return view("workshop", "Value workshop", "Workshop landing page", "", body)


def page_privacy():
    hero = phero(
        [("Home", ""), ("Privacy notice", None)],
        "Privacy notice",
        "How NTT DATA Business Solutions collects and uses personal data on this website.",
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap legal-copy">
    <div class="ph"><b>Copy to come</b>Privacy notice and cookie wording are supplied by the client by 14 December, as set out in the statement of work. This page uses the standard text template.</div>
    {note("legal, compliance and brand approval remain with the client.")}
  </div>
</section>'''
    return view("privacy", "Privacy notice", "Text page", "", body)


# --------------------------------------------------------------------------
# Shell
# --------------------------------------------------------------------------
def sitemap_dialog(count):
    def li(label, route, tpl, sub=False):
        cls = ' class="sub"' if sub else ""
        return f'<li{cls}><a href="#/{route}">{label}<small>{tpl}</small></a></li>'
    col1 = "<h3>Start</h3><ul>" + li("Home", "", "Homepage") + "</ul><h3>Themes</h3><ul>" + "".join(li(THEMES[k]["name"], k, "Theme page") for k in ORDER) + "</ul>"
    col1 += "<h3>Proof</h3><ul>" + li("Why NTT DATA", "why-ntt-data", "Partner page") + li("Industries", "industries", "Industries page") + li("Customer stories", "customer-stories", "Story index")
    col1 += "".join(li(s["industry"] + " story", f'customer-stories/{s["slug"]}', "Story page", True) for s in STORIES) + "</ul>"
    col2 = "<h3>Portfolio</h3><ul>" + li("All solutions", "portfolio", "Portfolio index")
    col2 += "".join(li(s["title"], f'portfolio/{s["slug"]}', "Solution page", True) for s in SOLUTIONS)
    col2 += li("ServiceNow alongside SAP", "portfolio/servicenow-and-sap", "Feature page", True) + "</ul>"
    col3 = "<h3>Demand generation</h3><ul>" + li("Insights", "insights", "Insights hub") + li("Insights and Vision Report", "insights/insights-and-vision-report", "Gated landing page", True)
    col3 += li("Thank you", "insights/thank-you", "Thank-you page", True) + li("Value workshop", "workshop", "Workshop landing page") + li("Contact", "contact", "Contact page") + "</ul>"
    col3 += "<h3>Legal</h3><ul>" + li("Privacy notice", "privacy", "Text page") + "</ul>"
    return f'''<dialog class="sitemap" id="sitemap" aria-labelledby="sitemapTitle">
  <div class="sm-head"><h2 id="sitemapTitle">All pages in this mock ({count})</h2><button type="button" id="pagesClose">Close</button></div>
  <div class="sm-body"><div>{col1}</div><div>{col2}</div><div>{col3}</div></div>
</dialog>'''


def build():
    pages = [page_home()] + [page_theme(k) for k in ORDER] + [page_portfolio()] + [page_solution(s) for s in SOLUTIONS]
    pages += [page_sap(), page_why(), page_industries(), page_stories()] + [page_story(s) for s in STORIES]
    pages += [page_insights(), page_report(), page_thanks(), page_workshop(), page_contact(), page_privacy()]
    count = len(pages)
    nav = "".join(
        f'<li><a href="#/{k}" data-nav="{k}" style="--c:{THEMES[k]["var"]}">{THEMES[k]["name"]}</a></li>' for k in ORDER
    ) + '<li><a href="#/portfolio" data-nav="portfolio">Portfolio</a></li><li><a href="#/industries" data-nav="industries">Industries</a></li><li><a href="#/why-ntt-data" data-nav="why">Why NTT DATA</a></li><li><a href="#/insights" data-nav="insights">Insights</a></li>'
    html = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NTT DATA ServiceNow site mock</title>
<meta name="description" content="Design mock: ServiceNow global portfolio website concept for NTT DATA Business Solutions.">
<meta name="robots" content="noindex, nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;700&amp;family=Noto+Serif:wght@300;400;500&amp;display=swap" rel="stylesheet">
<style>
{read("base.css")}{read("inner.css")}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<div class="mockbar" role="note" aria-label="About this mock">
  <div class="wrap">
    <span><strong>Design mock</strong> · Site concept v0.3 · Pixels and Ink for NTT DATA Business Solutions · Not a live site</span>
    <span class="tools">
      <span class="tpl">Template: <b id="tplName">Homepage</b></span>
      <button type="button" id="pagesBtn">All pages ({count})</button>
      <button type="button" id="notesToggle" aria-pressed="true">Review notes: on</button>
    </span>
  </div>
</div>

<header class="site-header" id="top">
  <div class="wrap header-row">
    <a class="brand" href="#/" aria-label="NTT DATA, home">
      {logo_img()}
    </a>
    <div class="lockup">
      {badge_img("lockup-badge", "ServiceNow")}
      <span>Global Elite <small>Partner</small></span>
    </div>
    <nav class="site-nav" aria-label="Primary"><ul>{nav}</ul></nav>
    <a class="btn btn-primary btn-sm header-cta" href="#/contact">Talk to an expert</a>
  </div>
</header>

<main id="main">
{"".join(pages)}
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <span class="brand">{logo_img("NTT DATA")}</span>
        <div class="foot-lockup">{badge_img("foot-badge")}</div>
      </div>
      <div>
        <h4>Themes</h4>
        <ul><li><a href="#/agile">Agile</a></li><li><a href="#/resilient">Resilient</a></li><li><a href="#/trusted">Trusted</a></li></ul>
      </div>
      <div>
        <h4>Portfolio</h4>
        <ul><li><a href="#/portfolio">All solutions</a></li><li><a href="#/portfolio/servicenow-and-sap">ServiceNow alongside SAP</a></li><li><a href="#/industries">Industries</a></li><li><a href="#/customer-stories">Customer stories</a></li></ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul><li><a href="#/why-ntt-data">Why NTT DATA</a></li><li><a href="#/insights">Insights</a></li><li><a href="#/workshop">Value workshop</a></li><li><a href="#/contact">Contact</a></li><li><a href="#/privacy">Privacy notice</a></li></ul>
      </div>
    </div>
    <div class="legal">
      <p>Design mock prepared by Pixels and Ink Ltd for review by NTT DATA Business Solutions Ltd. Not a published NTT DATA website. The NTT DATA logo, the ServiceNow partner badge and product names are trademarks of their owners.</p>
      <p>Site concept v0.3 · December 2026</p>
    </div>
  </div>
</footer>

{sitemap_dialog(count)}
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
{read("app.js")}</script>
</body>
</html>
'''
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    return count, len(html)


if __name__ == "__main__":
    n, size = build()
    print(f"Built index.html: {n} pages, {size / 1024:.0f} KB")
