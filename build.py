#!/usr/bin/env python3
"""Builds index.html, the single-file clickable mock, from content.py and the parts in src/.

Run:  python3 build.py
Edit copy in content.py, layout in the template functions below, styles in src/*.css.
"""
from pathlib import Path

from content import (
    AUDIENCES, BOILERPLATE, CLOSING, COUNTRIES, DELIVERY, ECOSYSTEM, HOOK, INDUSTRIES, ORDER, PAPER, PAPER_SUB,
    PILLARS, PITCH, PITCH_OPEN, PRODUCT_HEAD, PROMISE, REPORT, RUN, SOL, SOLUTIONS, STORIES,
)

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
VERSION = "v0.4"


def read(name):
    return (SRC / name).read_text(encoding="utf-8")


def pillar(key):
    return PILLARS.get(key, RUN)


def lower_first(text):
    """Lower-case the first letter unless the first word is an acronym (AI, IT)."""
    return text if text[1:2].isupper() else text[0].lower() + text[1:]


def name_html(key):
    """Pillar name with a quiet "Always" and a coloured full stop."""
    return f'<span class="alw">Always</span> {PILLARS[key]["word"]}<i>.</i>'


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


def cta_dark(primary=("Talk to an expert", "contact"), secondary=("Three ways to start", "get-started")):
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


def tag(key, prefix=""):
    p = pillar(key)
    return f'<span class="tag" style="--c:{p["var"]}">{prefix}{p["name"]}</span>'


def card(s):
    p = pillar(s["pillar"])
    chips = "".join(f"<li>{c}</li>" for c in s["chips"])
    return f'''<article class="card" data-theme="{s["pillar"]}" style="--c:{p["var"]}">
        {tag(s["pillar"])}
        <h3><a href="#/foundation/{s["slug"]}">{s["title"]}</a></h3>
        <p>{s["summary"]}</p>
        <ul>{chips}</ul>
      </article>'''


def filter_buttons(all_label, group_label):
    return f'<div class="filters" role="group" aria-label="{group_label}"><button type="button" data-filter="all" aria-pressed="true">{all_label}</button>' + "".join(
        f'<button type="button" data-filter="{k}" aria-pressed="false" style="--c:{PILLARS[k]["var"]}">{PILLARS[k]["name"]}</button>'
        for k in ORDER
    ) + "</div>"


def card_grid(solutions, filters=False):
    cards = "\n      ".join(card(s) for s in solutions)
    if not filters:
        return f'<div class="cards">\n      {cards}\n    </div>'
    return f'''<div class="filter-scope">
    {filter_buttons("Everything", "Filter by pillar")}
    <div class="cards" aria-live="polite">
      {cards}
    </div>
    </div>'''


def story_cards(stories, flush=False):
    items = "".join(
        f'''<article class="story" style="--c:{PILLARS[s["pillar"]]["var"]}">
        <div class="story-img"><span>{s["industry"]}</span></div>
        <div class="story-body">
          <h3><a href="#/customer-stories/{s["slug"]}">{s["title"]}</a></h3>
          <span class="link-arrow" aria-hidden="true">Read the story</span>
        </div>
      </article>'''
        for s in stories
    )
    cls = "stories flush" if flush else "stories"
    return f'<div class="{cls}">{items}</div>'


def delivery(intro="One team from the first assessment to day-to-day operation, so what we design is what we are prepared to run."):
    steps = "".join(f"<li><h3>{n}</h3><p>{d}</p></li>" for n, d in DELIVERY)
    return f'''<section class="section delivery">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker"><span class="now-dot" aria-hidden="true"></span>Designed, built and run by NTT DATA</p>
        <h2>We design it, build it and run it.</h2>
      </div>
      <p>{intro}</p>
    </div>
    <ol class="track three">{steps}</ol>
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
        <p>One foundation, an ecosystem already integrated, and a team that runs it as well as builds it.</p>
      </div>'''


def proof_card():
    return f'''<div class="proof-card">
      {PROOF_BADGE}
      <div class="stat"><b>500+</b><span>active ServiceNow clients</span></div>
      <div class="stat"><b>1,400+</b><span>ServiceNow practitioners</span></div>
      <div class="stat"><b>50</b><span>countries serviced</span></div>
    </div>'''


def proof_section():
    return f'''<section class="section tight">
  <div class="wrap">
    {proof_card()}
    <p class="after-link"><a class="link-arrow" href="#/why-ntt-data">What Global Elite partnership means for you</a></p>
  </div>
</section>'''


def cta_band(title, text, primary=("Talk to an expert", "contact"), secondary=("Three ways to start", "get-started"), wrap_section=True, extra=""):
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


COVER = '<div class="cover" aria-hidden="true"><b>NTT DATA</b><span>' + "<br>".join(f'{PILLARS[k]["name"]}.' for k in ORDER) + "</span></div>"
INSIDE = '''<ul class="inside">
            <li>Why the enterprise can't pause, and what that asks of operations</li>
            <li>The three pillars that keep it running, connected and resilient</li>
            <li>One foundation, built once and tuned for your industry</li>
          </ul>'''
PAPER_NOTE = "the practice paper is in progress. Title, cover and contents are placeholders drawn from the messaging grid."


def paper_band():
    return f'''<section class="section tight mist">
  <div class="wrap">
    <div class="band report">
      {COVER}
      <div>
        <p class="kicker">The practice paper</p>
        <h3>{HOOK} {PROMISE}</h3>
        <p>How NTT DATA builds an enterprise that is always on, always connected and always resilient.</p>
      </div>
      <div class="band-cta"><a class="btn btn-sun arrow" href="#/insights/practice-paper">Get the paper</a></div>
    </div>
  </div>
</section>'''


def interest_options():
    opts = ["The whole foundation"] + [f'{PILLARS[k]["name"]}: {lower_first(PILLARS[k]["theme"])}' for k in ORDER] + [s["title"] for s in SOLUTIONS]
    return "".join(f"<option>{o}</option>" for o in opts)


def form(prefix, title, intro, submit, thanks="", next_route="", flat=False, message=False, extra="", note_text=""):
    def text(fid, label, name, typ, auto, err, full=False):
        cls = "field full" if full else "field"
        return f'''<div class="{cls}">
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
    cls = "form flat" if flat else "form"
    n = note_text or "form shown for layout. In build it becomes a HubSpot form using the client's fields, lists and privacy wording."
    return f'''<div class="{cls}">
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
          {extra}
          <div class="field full">
            <label for="{prefix}-interest">I am most interested in</label>
            <select id="{prefix}-interest" name="interest">{interest_options()}</select>
          </div>
          {msg}
          <label class="consent" for="{prefix}-consent">
            <input id="{prefix}-consent" name="consent" type="checkbox">
            <span>I would like to hear from NTT DATA about ServiceNow services and events. You can unsubscribe at any time.</span>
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
PANEL_NOTE = note("illustrative UI drawn for the mock. Not a product screenshot.")


def panel(key):
    return f'''<div class="pillar-visual" style="--c:{PILLARS[key]["var"]}">
      {PANELS[key]}
    </div>'''


def stack_chips(key):
    return "".join(f"<span>{x}</span>" for x in PILLARS[key]["stack"])


def role_tabs():
    """Home page: the audience grid as tabs. One role at a time, all three pillars."""
    tabs, panels = "", ""
    for i, (label, rid, worry, entry, says) in enumerate(AUDIENCES):
        sel = "true" if i == 0 else "false"
        tabindex = "0" if i == 0 else "-1"
        hidden = "" if i == 0 else " hidden"
        tabs += f'<button type="button" role="tab" id="role-tab-{rid}" aria-controls="role-panel-{rid}" aria-selected="{sel}" tabindex="{tabindex}">{label}</button>'
        rows = ""
        for k in ORDER:
            p = PILLARS[k]
            badge = '<em class="entry-badge">Start here</em>' if k == entry else ""
            cls = ' class="entry"' if k == entry else ""
            rows += f'''<li{cls} style="--c:{p["var"]}">
            {tag(k)}{badge}
            <p>{says[k]}</p>
            <a class="link-arrow" href="#/{p["route"]}">Explore {p["name"]}</a>
          </li>'''
        panels += f'''<div class="role-panel" role="tabpanel" id="role-panel-{rid}" aria-labelledby="role-tab-{rid}" tabindex="0"{hidden}>
        <div class="role-worry"><span class="lbl">What keeps you up</span><p>{worry}</p></div>
        <ul class="says">{rows}</ul>
      </div>'''
    return f'''<div class="roles" data-tabs>
      <div class="role-tabs" role="tablist" aria-label="Choose your role">{tabs}</div>
      {panels}
    </div>'''


def connects():
    items = "".join(
        f'<li style="--c:{PILLARS[k]["var"]}">{tag(k)}<p>{PILLARS[k]["expand"]}</p></li>' for k in ORDER
    )
    return f'<ul class="connects" aria-label="How the three pillars connect">{items}</ul>'


def eco():
    return '<ul class="eco" aria-label="Ecosystem already integrated">' + "".join(f"<li>{e}</li>" for e in ECOSYSTEM) + "</ul>"


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def page_home():
    h1 = "".join(f'<span style="--c:{PILLARS[k]["var"]}">{name_html(k)}</span> ' for k in ORDER).strip()
    cols = "".join(
        f'''<a class="col" href="#/{PILLARS[k]["route"]}" style="--c:{PILLARS[k]["var"]}">
          <span class="col-num">{PILLARS[k]["num"]}</span>
          <span class="col-name"><small>Always </small>{PILLARS[k]["word"]}<i>.</i></span>
          <span class="col-theme">{PILLARS[k]["theme"]}</span>
          <span class="col-verbs">{"".join(f'<span class="chip">{v}</span>' for v in PILLARS[k]["verbs"])}</span>
        </a>'''
        for k in ORDER
    )
    hero = f'''
<!-- ============ HERO ============ -->
<section class="hero" aria-labelledby="hero-title">
  <canvas id="flow" aria-hidden="true"></canvas>
  <div class="wrap hero-grid">
    <div>
      <a class="hero-partner" href="#/why-ntt-data">
        {badge_img("hero-badge")}
        <span class="hp-text">
          <span class="hp-kicker">ServiceNow Partner Program</span>
          <span class="hp-title">The top tier of ServiceNow partnership</span>
          <span class="hp-link">What it means for you</span>
        </span>
      </a>
      <h1 id="hero-title">{h1}</h1>
      <p class="hero-hook">{HOOK} <strong>{PROMISE}</strong></p>
      <p class="hero-lede">{PITCH}</p>
      <div class="hero-cta">
        <a class="btn btn-sun arrow" href="#/home:pillars">See the three pillars</a>
        <button type="button" class="btn btn-ghost play" data-mock="Mock: on the live site this plays the 30-second film.">Watch the 30-second film</button>
      </div>
    </div>

    <div class="map" role="group" aria-label="Three pillars on one ServiceNow foundation">
      <div class="map-head">
        <b><span class="now-dot" aria-hidden="true"></span>Three pillars, one foundation</b>
        <span>Select a pillar</span>
      </div>
      <div class="cols">{cols}</div>
      <div class="base"><b>One foundation on ServiceNow</b><span>Built once, tuned for every industry</span></div>
      <div class="house-foot"><b>Designed, built and run by NTT DATA</b><span>with Armis, Veza and Moveworks</span></div>
    </div>
  </div>
</section>

<!-- ============ PROOF ============ -->
<section class="proof" aria-label="Partnership at a glance">
  <div class="wrap">
    {proof_card()}
    <div class="proof-note">
      {note("copy on this site is drawn from the messaging grid (first draft, 8 Dec 2026). Open question there: keep this umbrella line, or move to &quot;The Resilient Enterprise: Smarter. Simpler. Stronger.&quot;")}
      {note("the film button stands in for the 30-second sizzle (v01, 16 Nov 2026).")}
      {note("figures are from nttdata.com (group level, Dec 2026). Confirm the numbers the practice wants to use.")}
    </div>
  </div>
</section>'''

    intro = f'''
<!-- ============ THE TENSION ============ -->
<section class="intro" id="pillars" aria-labelledby="tension-title">
  <div class="wrap section-head" style="margin-bottom:0">
    <div>
      <p class="kicker">{HOOK}</p>
      <h2 id="tension-title">{PITCH_OPEN}</h2>
    </div>
    <div>
      <p>{PROMISE} Three pillars hold up an enterprise that never has to pause. Each one answers a question you are already asking: will it keep running, will my people get work done, and will it hold under pressure?</p>
      <p style="margin-top:14px">{note("pillar order follows the sizzle (On, Connected, Resilient). The grid asks whether Connected should lead.")}</p>
    </div>
  </div>
</section>'''

    bands = ""
    for i, k in enumerate(ORDER):
        p = PILLARS[k]
        cls = "pillar alt flip" if i == 1 else "pillar"
        ticks = "".join(f"<li><span><b>{a}.</b> {b}</span></li>" for a, b in p["ticks"])
        bands += f'''
<!-- ============ {p["name"].upper()} ============ -->
<section class="{cls}" id="p-{k}" style="--c:{p["var"]}" aria-labelledby="p-{k}-title">
  <div class="wrap pillar-grid">
    <div class="pillar-copy">
      <p class="pillar-num"><b>{p["num"]}</b>{p["theme"]}</p>
      <h2 class="pillar-word" id="p-{k}-title">{name_html(k)}</h2>
      <h3>{p["headline"]}</h3>
      <p class="pillar-q">{p["provoke"]}</p>
      <p>{p["problem"]} We deliver {lower_first(p["deliver"])}</p>
      <ul class="ticks">{ticks}</ul>
      <p class="value"><b>Business value</b>{p["value"]}</p>
      <div class="products">
        <span class="lbl">ServiceNow and partner stack</span>
        {stack_chips(k)}
      </div>
      <a class="link-arrow" href="#/{p["route"]}">Explore {p["name"]}</a>
    </div>
    <div class="pillar-visual">
      {PANELS[k]}
      <p class="visual-note">{PANEL_NOTE}</p>
    </div>
  </div>
</section>'''

    foundation = f'''
<!-- ============ ONE FOUNDATION ============ -->
<section class="section portfolio" id="foundation" aria-labelledby="foundation-title">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">One foundation</p>
        <h2 id="foundation-title">One foundation on ServiceNow. Built once, tuned for every industry.</h2>
      </div>
      <div>
        <p>Designed, built and run by NTT DATA, with an ecosystem already integrated.</p>
        {eco()}
      </div>
    </div>
    <p class="lbl">Each pillar makes the others stronger</p>
    {connects()}
    {card_grid(SOLUTIONS, filters=True)}
    <p style="margin-top:22px">{note("which ServiceNow products and partners are named externally per pillar is an open question in the grid. Solution pages are draft.")}</p>
  </div>
</section>'''

    ind_cards = "".join(
        f'<li style="--c:{PILLARS[k]["var"]}">{tag(k)}<h3>{name}</h3><p>{line}</p></li>' for name, k, line in INDUSTRIES
    )
    industries = f'''
<!-- ============ TUNED FOR EVERY INDUSTRY ============ -->
<section class="section" id="industries" aria-labelledby="industries-title">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Tuned for every industry</p>
        <h2 id="industries-title">Built once. Tuned for yours.</h2>
      </div>
      <p>The same foundation, led by the pillar that matters most in your sector.</p>
    </div>
    <ul class="ind-grid">
      {ind_cards}
      <li class="more"><h3>Not listed?</h3><p>Tell us your sector and we will show you how the foundation is tuned for it.</p><a class="link-arrow" href="#/contact">Talk to an expert</a></li>
    </ul>
    <p style="margin-top:26px"><a class="link-arrow" href="#/industries">See all industries</a></p>
    <p style="margin-top:14px">{note("the 11 sectors are those in the sizzle. The practice's focus industries also include airlines, energy and utilities, and public sector. Align before publishing.")}</p>
  </div>
</section>'''

    roles = f'''
<!-- ============ FOR YOUR ROLE ============ -->
<section class="section mist" id="roles" aria-labelledby="roles-title">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">For your role</p>
        <h2 id="roles-title">The same three pillars, in the words that matter to you.</h2>
      </div>
      <p>Choose your role to see where most people in your seat start, and what each pillar means for you.</p>
    </div>
    {role_tabs()}
  </div>
</section>'''

    elite = f'''
<!-- ============ GLOBAL ELITE ============ -->
<section class="section elite" id="partner" aria-labelledby="partner-title">
  <div class="wrap elite-grid">
    <div>
      <p class="kicker"><span class="now-dot" aria-hidden="true"></span>Why NTT DATA</p>
      <h2 id="partner-title">Global <em>Elite</em>. The top tier of ServiceNow partnership.</h2>
      <p class="elite-lede">ServiceNow groups its partners into five segments. Global Elite is the highest, reserved for partners with proven scale, certified skills and customer results in every region.</p>
      <ol class="ladder" aria-label="ServiceNow partner segments, lowest to highest">
        <li style="--i:1">Registered</li>
        <li style="--i:2">Select</li>
        <li style="--i:3">Premier</li>
        <li style="--i:4">Elite</li>
        <li style="--i:5" class="top">Global Elite</li>
      </ol>
      <p class="ladder-cap">NTT DATA sits in the top segment.</p>
      <p style="margin-top:12px">{note("segment names need checking against the current ServiceNow Partner Program guide.")}</p>
      <p style="margin-top:30px"><a class="btn btn-ghost arrow" href="#/why-ntt-data">Why NTT DATA</a></p>
    </div>
    <ul class="points">
      <li>
        <h3>One foundation, already integrated</h3>
        <p>ServiceNow, Armis, Veza and Moveworks come together in one foundation, so you are not the first to connect them.</p>
      </li>
      <li>
        <h3>We run it as well as build it</h3>
        <p>NTT DATA designs, builds and operates the foundation, and is scaling the ServiceNow AI Platform across its own global operations as a lighthouse customer.</p>
      </li>
      <li>
        <h3>Strategic AI delivery partner</h3>
        <p>In November 2025 ServiceNow named NTT DATA a strategic AI delivery partner, in a multi-year initiative across industries and regions.</p>
      </li>
      <li>
        <h3>One team in 50 countries</h3>
        <p>More than 1,400 ServiceNow practitioners deliver the same methods and quality wherever you operate.</p>
        {note("the first two points follow the grid's proof of difference. The rest are from nttdata.com and the 5 Nov 2025 press release. Client to approve.")}
      </li>
    </ul>
  </div>
</section>'''

    stories = f'''
<!-- ============ PROOF: STORIES ============ -->
<section class="section" id="stories" aria-labelledby="stories-title">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Proof</p>
        <h2 id="stories-title">Enterprises that keep running.</h2>
      </div>
      <p>How organisations use ServiceNow with NTT DATA.</p>
    </div>
    {story_cards(STORIES, flush=True)}
    <p style="margin-top:28px"><a class="link-arrow" href="#/customer-stories">All customer stories</a></p>
    <div class="stories-note">
      {note("the grid lists proof points as client example TBC. These three stories are published on nttdata.com and stand in until one or two per pillar are named.")}
      {note("coloured panels mark where photography from the NTT DATA brand library will go.")}
    </div>
  </div>
</section>'''

    # the grid's closing line, kept as written; each "Always ..." phrase stays on one line
    closing = CLOSING
    for k in ORDER:
        closing = closing.replace(PILLARS[k]["name"] + ".", f'<span class="nw" style="--c:{PILLARS[k]["var"]}">{PILLARS[k]["name"]}<i>.</i></span>')
    closing = closing.replace("In every industry.", '<span class="nw">In every industry.</span>')
    gated = f'''
<!-- ============ GATED PAPER ============ -->
<section class="section gated" id="paper" aria-labelledby="paper-title">
  <div class="wrap gated-grid">
    <div>
      <p class="kicker">The practice paper</p>
      <h2 id="paper-title">{HOOK} {PROMISE}</h2>
      <p class="gated-lede">How NTT DATA builds an enterprise that is always on, always connected and always resilient, on one ServiceNow foundation.</p>
      <div class="report">
        {COVER}
        {INSIDE}
      </div>
      {note(PAPER_NOTE)}
    </div>
    {form("home", "Get the paper", "Tell us where to send it. It takes less than a minute.", "Send me the paper", next_route="insights/thank-you")}
  </div>
</section>

<!-- ============ CLOSING CTA ============ -->
<section class="closing" aria-labelledby="closing-title">
  <div class="wrap closing-grid">
    <h2 id="closing-title">{closing}</h2>
    <div class="closing-cta">
      <a class="btn btn-primary arrow" href="#/contact">Talk to a ServiceNow expert</a>
      <a class="btn btn-line" href="#/get-started">Three ways to start</a>
    </div>
  </div>
</section>'''

    return view("home", "Home", "Homepage", "", hero + intro + bands + foundation + industries + roles + elite + stories + gated, hidden=False)


def page_pillar(key):
    p = PILLARS[key]
    i = ORDER.index(key)
    prev_k, next_k = ORDER[i - 1], ORDER[(i + 1) % 3]
    sols = [s for s in SOLUTIONS if s["pillar"] == key]
    hero = phero(
        [("Home", ""), (p["name"], None)],
        name_html(key), p["key"], c=p["var"], cls="theme",
        kicker=f'<p class="kicker" style="color:{p["var"]}">{p["num"]} · {p["theme"]}</p>',
        after_h1=f'<p class="phero-promise">{p["headline"]}</p>',
        ctas=cta_dark((p["cta"], "get-started"), ("Talk to an expert", "contact")),
        aside=f'<div>{panel(key)}<p class="visual-note">{PANEL_NOTE}</p></div>',
    )
    support = ""
    for title, text, proof, tbc in p["support"]:
        label = "Proof to come" if tbc else "How"
        cls = "metric" if tbc else "metric solid"
        support += f'<li><h3>{title}</h3><p>{text}</p><div class="{cls}"><b>{label}</b>{proof}</div></li>'
    roles = ""
    for label, rid, worry, entry, says in AUDIENCES:
        badge = '<span class="entry-badge">Usual starting point</span>' if entry == key else ""
        cls = ' class="entry"' if entry == key else ""
        roles += f'<li{cls}><h3>{label}</h3><p>{says[key]}</p>{badge}</li>'
    objections = "".join(
        f'<li><p class="they"><span class="lbl">The concern</span>&ldquo;{a}&rdquo;</p><p class="we"><span class="lbl">Our answer</span>{b}</p></li>'
        for a, b in p["objections"]
    )
    led = [(name, line) for name, k, line in INDUSTRIES if k == key]
    led_items = "".join(f"<li><h3>{name}</h3><p>{line}</p></li>" for name, line in led)
    pstories = [s for s in STORIES if s["pillar"] == key]
    story_block = ""
    if pstories:
        story_block = f'''<p class="lead" style="margin-top:22px">Published stories closest to this pillar:</p>
      <ul class="plain" style="margin-top:14px">{"".join(f'<li><a href="#/customer-stories/{s["slug"]}">{s["title"]}</a></li>' for s in pstories)}</ul>'''
    body = f'''{hero}
<section class="section" style="--c:{p["var"]}">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Why now</p>
        <h2>{p["kit_headline"]}</h2>
      </div>
      <p>{p["why_now"]}</p>
    </div>
    <div class="fromto-head" aria-hidden="true"><span>The problem</span><span>What we deliver</span></div>
    <ul class="fromto">
      <li><span class="from"><span class="vh">The problem</span>{p["problem"]}</span><span class="arr" aria-hidden="true">&rarr;</span><span class="to"><span><span class="vh">What we deliver</span>{p["deliver"]}</span></span></li>
    </ul>
  </div>
</section>
<section class="section mist" style="--c:{p["var"]}">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">How it works</p>
        <h2>{p["how_title"]}</h2>
      </div>
      <p>{p["kit_subhead"]}</p>
    </div>
    <ul class="support">{support}</ul>
    <p style="margin-top:22px">{note("dashed boxes are the proof the grid says to source (all TBC). Each becomes a figure once the client supplies it.")}</p>
  </div>
</section>
<section class="section portfolio" style="background:#fff">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Business value</p>
        <h2>{p["value"]}</h2>
      </div>
      <div class="products">
        <span class="lbl">ServiceNow and partner stack</span>
        {stack_chips(key)}
      </div>
    </div>
    {card_grid(sols)}
    <p class="after-link"><a class="link-arrow" href="#/foundation">See the whole foundation</a></p>
  </div>
</section>
<section class="section mist" style="--c:{p["var"]}">
  <div class="wrap two-col">
    <div>
      <p class="kicker">For your role</p>
      <h2>What {p["name"]} means for you.</h2>
      <p class="lead">The same pillar, said the way each role hears it.</p>
    </div>
    <ul class="rolelist">{roles}</ul>
  </div>
</section>
<section class="section" style="--c:{p["var"]}">
  <div class="wrap">
    <div class="section-head single">
      <div>
        <p class="kicker">Questions we hear</p>
        <h2>Fair challenges, straight answers.</h2>
      </div>
    </div>
    <ul class="objections">{objections}</ul>
  </div>
</section>
<section class="section mist" style="--c:{p["var"]}">
  <div class="wrap two-col">
    <div>
      <p class="kicker">Proof</p>
      <h2>{p["name"]} in practice.</h2>
      <div class="ph" style="margin-top:24px"><b>Client example to be confirmed</b>One named client story for this pillar: the situation, what changed and the result that proves it.</div>
      {story_block}
      <p style="margin-top:16px">{note("open question in the grid: which one or two client stories per pillar can be named.")}</p>
    </div>
    <div>
      <p class="kicker">Where it leads</p>
      <ul class="led">{led_items}</ul>
      <p class="after-link"><a class="link-arrow" href="#/industries">See all industries</a></p>
    </div>
  </div>
</section>
{cta_band(p["cta"] + ".", p["decide"], primary=("See how to start", "get-started"), secondary=("Talk to an expert", "contact"), extra=note("open question in the grid: confirm the assessment and pilot offers exist and are priced."))}
{proof_section()}
<nav class="wrap pager" aria-label="Other pillars">
  <a href="#/{PILLARS[prev_k]["route"]}" style="--c:{PILLARS[prev_k]["var"]}"><small>Previous pillar</small><span>{name_html(prev_k)}</span></a>
  <a href="#/{PILLARS[next_k]["route"]}" style="--c:{PILLARS[next_k]["var"]}"><small>Next pillar</small><span>{name_html(next_k)}</span></a>
</nav>'''
    return view(p["route"], p["name"], "Pillar page", key, body)


def page_foundation():
    rows = "".join(
        f'<div class="row"><dt><a href="#/{PILLARS[k]["route"]}">{PILLARS[k]["name"]}</a></dt><dd><div class="chips">{"".join(f"""<span class="chip">{x}</span>""" for x in PILLARS[k]["stack"])}</div></dd></div>'
        for k in ORDER
    )
    aside = f'''<div><div class="glance">
        <p class="glance-title"><span class="now-dot" aria-hidden="true"></span>What is in the foundation</p>
        <dl>{rows}</dl>
      </div><p class="visual-note" style="margin-top:14px">{note("stack per pillar as listed in the grid. Which products and partners are named externally is still to be confirmed.")}</p></div>'''
    hero = phero(
        [("Home", ""), ("Foundation", None)],
        "One foundation on ServiceNow.",
        "Built once, tuned for every industry. Designed, built and run by NTT DATA, with Armis, Veza and Moveworks already integrated.",
        kicker='<p class="kicker" style="color:var(--sun)">The foundation</p>',
        ctas=cta_dark(("Three ways to start", "get-started"), ("Talk to an expert", "contact")),
        aside=aside,
    )
    body = f'''{hero}
<section class="section portfolio">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Three pillars, one foundation</p>
        <h2>Each pillar makes the others stronger.</h2>
      </div>
      <p>Most organisations start with one pillar. Because they share a foundation, the second and third build on what is already in place.</p>
    </div>
    {connects()}
    {card_grid(SOLUTIONS, filters=True)}
    <p style="margin-top:22px">{note("solution pages are draft copy built from the grid and public product descriptions.")}</p>
  </div>
</section>
{delivery()}
{cta_band("Not sure where to start?", "Each pillar has a first step sized to prove value before you commit to more.", primary=("Three ways to start", "get-started"), secondary=("Talk to an expert", "contact"))}'''
    return view("foundation", "Foundation", "Foundation index", "foundation", body)


def glance_solution(s):
    p = pillar(s["pillar"])
    label = "Products" if s["head"] is PRODUCT_HEAD else "Includes"
    chips = "".join(f'<span class="chip">{c}</span>' for c in s["chips"])
    if s["pillar"] in PILLARS:
        pill = f'<a href="#/{p["route"]}">{p["name"]}</a>: {lower_first(p["theme"])}'
        first = f'<a href="#/get-started">{PILLARS[s["pillar"]]["offer"][0]}</a>'
    else:
        pill = "All three pillars"
        first = '<a href="#/get-started">An assessment or pilot</a>'
    return f'''<div class="glance">
        <p class="glance-title"><span class="now-dot" aria-hidden="true"></span>At a glance</p>
        <dl>
          <div class="row"><dt>Pillar</dt><dd>{pill}</dd></div>
          <div class="row"><dt>{label}</dt><dd><div class="chips">{chips}</div></dd></div>
          <div class="row"><dt>Delivered as</dt><dd>Designed, built and run by NTT DATA</dd></div>
          <div class="row"><dt>First step</dt><dd>{first}</dd></div>
        </dl>
      </div>'''


def page_solution(s):
    p = pillar(s["pillar"])
    head = s["head"]
    outcomes = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in s["outcomes"])
    rows = "".join(
        f'<div class="prow"><h3>{a}</h3><p><span class="lbl">{head[2]}</span>{b}</p><p><span class="lbl">{head[3]}</span>{c}</p></div>'
        for a, b, c in s["rows"]
    )
    related = [x for x in SOLUTIONS if x["pillar"] == s["pillar"] and x is not s]
    if SOL[s["also"]] not in related:
        related.append(SOL[s["also"]])
    related = related[:3]
    if s["pillar"] == "run":
        talk = "Talk to us about running it for you."
    elif s["title"].startswith("Now Assist"):
        talk = f'Talk to us about {s["title"]}.'
    else:
        talk = f'Talk to us about {lower_first(s["title"])}.'
    hero = phero(
        [("Home", ""), ("Foundation", "foundation"), (s["title"], None)],
        s["title"], s["lede"], kicker=tag(s["pillar"]), c=p["var"],
        ctas=cta_dark(), aside=glance_solution(s),
        extra=note("draft page. Copy follows the messaging grid where it can; product and partner detail is to be confirmed."),
    )
    body = f'''{hero}
<section class="section" style="--c:{p["var"]}">
  <div class="wrap">
    <div class="section-head single">
      <div>
        <p class="kicker">Outcomes</p>
        <h2>What it changes.</h2>
      </div>
    </div>
    <ul class="outcomes">{outcomes}</ul>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head single">
      <div>
        <p class="kicker">On the foundation</p>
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
        <p class="kicker">Related</p>
        <h2>Often delivered together.</h2>
      </div>
    </div>
    {card_grid(related)}
  </div>
</section>
{cta_band(talk, "Tell us what you are trying to achieve and we will put you in touch with the right specialist for your industry and region.")}'''
    return view(f'foundation/{s["slug"]}', s["title"], "Solution page", "foundation", body)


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
      </div><p class="visual-note" style="margin-top:14px">''' + note("segment names as on the homepage. Check against the current ServiceNow Partner Program guide.") + "</p></div>"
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
    <div class="proof-note">{note("figures and awards are from nttdata.com (group level, Dec 2026). Confirm what the practice wants to use.")}</div>
  </div>
</section>
<section class="section elite">
  <div class="wrap elite-grid">
    <div>
      <p class="kicker"><span class="now-dot" aria-hidden="true"></span>Proof of difference</p>
      <h2 style="font-size:clamp(34px,4vw,52px)">Three reasons the foundation holds.</h2>
      <p class="elite-lede">A Global Elite partnership, one foundation with an ecosystem already integrated, and a team that runs it as well as builds it.</p>
      {eco()}
    </div>
    <ul class="points">
      <li><h3>ServiceNow Global Elite Partner</h3><p>The top segment of the ServiceNow Partner Program. In November 2025 ServiceNow also named NTT DATA a strategic AI delivery partner, in a multi-year initiative across industries and regions.</p></li>
      <li><h3>One foundation, already integrated</h3><p>ServiceNow, Armis, Veza and Moveworks come together in one foundation, so you are not the first to connect them.</p></li>
      <li><h3>We run it as well as build it</h3><p>NTT DATA designs, builds and operates the foundation, and is scaling the ServiceNow AI Platform across its own global operations as a lighthouse customer.</p></li>
      <li><h3>One team in 50 countries</h3><p>More than 1,400 ServiceNow practitioners deliver the same methods and quality wherever you operate.</p>{note("the three reasons follow the grid's proof of difference. Supporting facts are from nttdata.com and the 5 Nov 2025 press release. Client to approve.")}</li>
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
        <p class="kicker">The Global ServiceNow Practice</p>
        <h2>For enterprises that cannot afford to stop.</h2>
      </div>
      <p>{BOILERPLATE}</p>
    </div>
    <div class="stats-row">
      <div class="stat"><b>$30bn+</b><span>business and technology services group</span></div>
      <div class="stat"><b>75%</b><span>of the Fortune Global 100 served</span></div>
      <div class="stat"><b>70+</b><span>countries with NTT DATA experts</span></div>
      <div class="stat"><b>$3bn+</b><span>invested in R&amp;D each year</span></div>
    </div>
    <div class="proof-note">{note("paragraph is the 75-word boilerplate from the grid. Group figures are from NTT DATA's November 2025 press release; use the current ones at build.")}</div>
  </div>
</section>
{delivery()}
{cta_band("See what a Global Elite Partner can do for you.", "Start with a conversation about your goals, or pick one of three first steps.")}'''
    return view("why-ntt-data", "Why NTT DATA", "Partner page", "why", body)


def page_industries():
    items = ""
    for name, k, line in INDUSTRIES:
        p = PILLARS[k]
        items += f'''<li data-theme="{k}" style="--c:{p["var"]}">{tag(k, "Leads with ")}<h3>{name}</h3><p>{line}</p><div class="rel"><a href="#/{p["route"]}">Explore {p["name"]}</a></div></li>'''
    hero = phero(
        [("Home", ""), ("Industries", None)],
        "Built once. Tuned for every industry.",
        "The foundation is the same wherever you work. What changes is the pillar that leads, and what it has to protect.",
        kicker='<p class="kicker" style="color:var(--sun)">Industries</p>',
        ctas=cta_dark(),
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap filter-scope">
    {filter_buttons("All industries", "Filter industries by the pillar that leads")}
    <ul class="ind-list" aria-live="polite">{items}</ul>
    <p style="margin-top:22px">{note("industries, lead pillars and lines are from the grid. Its open question: the practice's focus industries also include airlines, energy and utilities, and public sector. Align before publishing.")}</p>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="kicker">Customer stories</p>
        <h2>Enterprises that keep running.</h2>
      </div>
      <p>How NTT DATA clients in life sciences, the public sector and energy use ServiceNow.</p>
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
        "How organisations use ServiceNow with NTT DATA to stay always on, always connected and always resilient.",
        kicker='<p class="kicker" style="color:var(--sun)">Proof</p>',
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    {story_cards(STORIES, flush=True)}
    <div class="stories-note">
      {note("story titles are published on nttdata.com. The grid lists proof points as client example TBC: one or two stories per pillar still to be named and approved.")}
      {note("coloured panels mark where photography from the NTT DATA brand library will go.")}
    </div>
  </div>
</section>
{proof_section()}
{cta_band("Want results like these?", "Tell us what you are trying to achieve and we will show you how similar organisations approached it.")}'''
    return view("customer-stories", "Customer stories", "Story index", "", body)


def page_story(s):
    p = PILLARS[s["pillar"]]
    prods = "".join(f"<li>{x}</li>" for x in s["products"]) or "<li>To be confirmed</li>"
    rel = "".join(f'<a href="#/foundation/{r}">{SOL[r]["title"]}</a>' for r in s["related"])
    hero = phero(
        [("Home", ""), ("Customer stories", "customer-stories"), (s["industry"], None)],
        s["title"], s["fact"], c=p["var"],
        kicker=f'<span class="tag" style="--c:{p["var"]}">{s["industry"]} · {p["name"]}</span>',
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
        <div class="row"><dt>Pillar</dt><dd><a href="#/{p["route"]}">{p["name"]}</a></dd></div>
        <div class="row"><dt>ServiceNow products</dt><dd><ul>{prods}</ul></dd></div>
        <div class="row"><dt>Related</dt><dd><div class="rel" style="flex-direction:column;gap:6px">{rel}</div></dd></div>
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
        "The thinking behind an enterprise that never has to pause, from the people who design, build and run it.",
        kicker='<p class="kicker" style="color:var(--sun)">Film, papers and guides</p>',
    )

    def slot(kind, title, text):
        return f'''<article class="res slot">
        <span class="type">{kind} · Content slot</span>
        <h3>{title}</h3>
        <p>{text}</p>
      </article>'''
    body = f'''{hero}
<section class="section tight">
  <div class="wrap">
    <div class="band report">
      {COVER}
      <div>
        <p class="kicker">Featured paper</p>
        <h3>{PAPER}</h3>
        <p>{PAPER_SUB}. {HOOK} {PROMISE}</p>
      </div>
      <div class="band-cta"><a class="btn btn-sun arrow" href="#/insights/practice-paper">Get the paper</a></div>
    </div>
  </div>
</section>
<section class="section mist">
  <div class="wrap">
    <div class="section-head single"><div><p class="kicker">Library</p><h2>More to watch and read.</h2></div></div>
    <div class="res-grid">
      <article class="res">
        <span class="type">Film · 30 seconds</span>
        <h3>{PAPER}</h3>
        <p>The idea in half a minute. {HOOK} {PROMISE}</p>
        <button type="button" class="link-arrow" data-mock="Mock: on the live site this plays the 30-second film.">Watch the film</button>
      </article>
      <article class="res">
        <span class="type">Report · 2026/27</span>
        <h3>{REPORT}</h3>
        <p>Where ServiceNow customers are investing next.</p>
        <button type="button" class="link-arrow" data-mock="Mock: on the live site this opens the report.">Read the report</button>
      </article>
      <article class="res">
        <span class="type">News · November 2025</span>
        <h3>ServiceNow and NTT DATA expand their strategic partnership</h3>
        <p>What the multi-year AI delivery partnership means for clients.</p>
        <a class="link-arrow" href="#/why-ntt-data">Read more</a>
      </article>
      {slot("Point of view", "An article that names the tension: the enterprise can't pause", "Awareness asset listed in the grid's buyer journey.")}
      {slot("Webinar or playbook", "The model behind each pillar, and an industry playbook", "Consideration assets listed in the grid's buyer journey.")}
      {slot("Datasheet", "Assessment and pilot datasheets, one per pillar", "Decision assets listed in the grid's buyer journey.")}
    </div>
    <p style="margin-top:22px">{note("the report title is real (nttdata.com). The film is the sizzle. Dashed cards are empty slots for the assets the grid names by buyer stage, to be supplied by the client.")}</p>
  </div>
</section>
{cta_band("Prefer to talk it through?", "Our ServiceNow advisers can walk you through the three pillars and what they mean for your organisation.")}'''
    return view("insights", "Insights", "Insights hub", "insights", body)


def page_paper():
    f = form("paper", "Get the paper", "Tell us where to send it. It takes less than a minute.", "Send me the paper", next_route="insights/thank-you")
    body = f'''<div class="landing">
<section class="gated">
  <div class="wrap">
    {crumbs([("Home", ""), ("Insights", "insights"), ("The practice paper", None)])}
    <div class="gated-grid">
      <div>
        <p class="kicker">The practice paper</p>
        <h1 tabindex="-1" style="color:#fff;font-size:clamp(36px,4.4vw,58px);line-height:1.06">{HOOK} {PROMISE}</h1>
        <p class="gated-lede">How NTT DATA builds an enterprise that is always on, always connected and always resilient, on one ServiceNow foundation.</p>
        <div class="report">
          {COVER}
          {INSIDE}
        </div>
        {note(PAPER_NOTE)}
      </div>
      {f}
    </div>
  </div>
</section>
</div>
{proof_section()}'''
    return view("insights/practice-paper", "The practice paper", "Gated landing page", "insights", body)


def page_thanks():
    nexts = [
        ("First steps", "Turn the paper into a first step", "An assessment or a four-week pilot, one for each pillar.", "Three ways to start", "get-started"),
        ("Foundation", "See what the foundation is made of", "The ServiceNow products and partners behind each pillar.", "Explore the foundation", "foundation"),
        ("Contact", "Talk it through", "Our advisers can walk you through what the paper means for your organisation.", "Talk to an expert", "contact"),
    ]
    cards = "".join(
        f'<article class="res"><span class="type">{a}</span><h3>{b}</h3><p>{c}</p><a class="link-arrow" href="#/{e}">{d}</a></article>'
        for a, b, c, d, e in nexts
    )
    hero = phero(
        [("Home", ""), ("Insights", "insights"), ("Thank you", None)],
        "Your paper is ready.",
        "Thank you. We have also emailed you a link to the paper.",
        kicker='<p class="kicker" style="color:var(--now-green)"><span class="now-dot" aria-hidden="true"></span>Thank you</p>',
        ctas='<div class="dl-row"><button type="button" class="btn btn-sun arrow" data-mock="Mock: on the live site this downloads the paper from HubSpot.">Download the paper</button></div>',
        extra=note("thank-you page shown after either paper form. The email and download are handled by HubSpot at build."),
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
        <li><div><b>We match you with a specialist</b><span>Someone who knows your industry and the pillar you asked about.</span></div></li>
        <li><div><b>A first conversation</b><span>We listen to your goals and where you are with ServiceNow today.</span></div></li>
        <li><div><b>A suggested first step</b><span>Usually an assessment or a short pilot, sized to prove value before you commit to more.</span></div></li>
      </ol>
      {mini_badge()}
    </div>
  </div>
</section>'''
    return view("contact", "Contact", "Contact page", "", body)


def page_start():
    offers = ""
    for k in ORDER:
        p = PILLARS[k]
        title, text = p["offer"]
        offers += f'''<li style="--c:{p["var"]}">
        {tag(k)}
        <h3>{title}</h3>
        <p class="lead">{p["decide"]}</p>
        <p>{text}</p>
        <a class="link-arrow" href="#/get-started:start-form">Request this</a>
      </li>'''
    opts = "".join(f"<option>{PILLARS[k]['offer'][0]}</option>" for k in ORDER) + "<option>Not sure yet</option>"
    extra = f'''<div class="field full">
            <label for="start-offer">I would like to start with</label>
            <select id="start-offer" name="offer">{opts}</select>
          </div>'''
    f = form("start", "Request a first step", "We will come back to you with scope and dates.", "Send my request",
             thanks="On the live site our team would now contact you to agree scope and dates.", flat=True, extra=extra)
    hero = phero(
        [("Home", ""), ("Three ways to start", None)],
        "Three ways to start.",
        "Each pillar has a first step sized to prove value before you commit to more. Pick the one closest to what keeps you up.",
        kicker='<p class="kicker" style="color:var(--sun)">Assessments and pilot</p>',
        ctas='<div class="hero-cta"><a class="btn btn-sun arrow" href="#/get-started:start-form">Request a first step</a></div>',
        extra=note("open question in the grid: confirm the assessment and pilot offers exist and are priced. Descriptions here are draft."),
    )
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    <ul class="offers">{offers}</ul>
  </div>
</section>
<section class="section mist" id="start-form">
  <div class="wrap split">
    <div class="side">
      <h2>What happens next</h2>
      <ol class="nexts">
        <li><div><b>A short call</b><span>We confirm which first step fits and who should be involved.</span></div></li>
        <li><div><b>The assessment or pilot</b><span>Run with your team, on your data, with a clear end date.</span></div></li>
        <li><div><b>A decision you can stand behind</b><span>What it proved, what it would take to scale, and what we would run for you.</span></div></li>
      </ol>
      {mini_badge()}
    </div>
    {f}
  </div>
</section>'''
    return view("get-started", "Three ways to start", "Offer landing page", "", body)


def page_privacy():
    hero = phero(
        [("Home", ""), ("Privacy notice", None)],
        "Privacy notice",
        "How NTT DATA collects and uses personal data on this website.",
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
    col1 = "<h3>Start</h3><ul>" + li("Home", "", "Homepage") + "</ul><h3>Pillars</h3><ul>" + "".join(li(PILLARS[k]["name"], PILLARS[k]["route"], "Pillar page") for k in ORDER) + "</ul>"
    col1 += "<h3>Proof</h3><ul>" + li("Why NTT DATA", "why-ntt-data", "Partner page") + li("Industries", "industries", "Industries page") + li("Customer stories", "customer-stories", "Story index")
    col1 += "".join(li(s["industry"] + " story", f'customer-stories/{s["slug"]}', "Story page", True) for s in STORIES) + "</ul>"
    col2 = "<h3>Foundation</h3><ul>" + li("The foundation", "foundation", "Foundation index")
    col2 += "".join(li(s["title"], f'foundation/{s["slug"]}', "Solution page", True) for s in SOLUTIONS) + "</ul>"
    col3 = "<h3>Demand generation</h3><ul>" + li("Insights", "insights", "Insights hub") + li("The practice paper", "insights/practice-paper", "Gated landing page", True)
    col3 += li("Thank you", "insights/thank-you", "Thank-you page", True) + li("Three ways to start", "get-started", "Offer landing page") + li("Contact", "contact", "Contact page") + "</ul>"
    col3 += "<h3>Legal</h3><ul>" + li("Privacy notice", "privacy", "Text page") + "</ul>"
    return f'''<dialog class="sitemap" id="sitemap" aria-labelledby="sitemapTitle">
  <div class="sm-head"><h2 id="sitemapTitle">All pages in this mock ({count})</h2><button type="button" id="pagesClose">Close</button></div>
  <div class="sm-body"><div>{col1}</div><div>{col2}</div><div>{col3}</div></div>
</dialog>'''


def build():
    pages = [page_home()] + [page_pillar(k) for k in ORDER] + [page_foundation()] + [page_solution(s) for s in SOLUTIONS]
    pages += [page_why(), page_industries(), page_stories()] + [page_story(s) for s in STORIES]
    pages += [page_insights(), page_paper(), page_thanks(), page_start(), page_contact(), page_privacy()]
    count = len(pages)
    pillars_nav = "".join(
        f'<li><a href="#/{PILLARS[k]["route"]}" data-nav="{k}" style="--c:{PILLARS[k]["var"]}" aria-label="{PILLARS[k]["name"]}">{PILLARS[k]["word"]}</a></li>'
        for k in ORDER
    )
    nav = f'<li class="nav-pillars"><span class="nav-always" aria-hidden="true">Always</span><ul>{pillars_nav}</ul></li>'
    nav += '<li><a href="#/foundation" data-nav="foundation">Foundation</a></li><li><a href="#/industries" data-nav="industries">Industries</a></li><li><a href="#/why-ntt-data" data-nav="why">Why NTT DATA</a></li><li><a href="#/insights" data-nav="insights">Insights</a></li>'
    foot_pillars = "".join(f'<li><a href="#/{PILLARS[k]["route"]}">{PILLARS[k]["name"]}</a></li>' for k in ORDER)
    html = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NTT DATA ServiceNow site mock</title>
<meta name="description" content="Design mock: ServiceNow site concept for NTT DATA's Global ServiceNow Practice.">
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
    <span><strong>Design mock</strong> · Site concept {VERSION} · Pixels and Ink for NTT DATA Business Solutions · Not a live site</span>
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
        <h4>Pillars</h4>
        <ul>{foot_pillars}</ul>
      </div>
      <div>
        <h4>Foundation</h4>
        <ul><li><a href="#/foundation">The foundation</a></li><li><a href="#/industries">Industries</a></li><li><a href="#/customer-stories">Customer stories</a></li><li><a href="#/get-started">Three ways to start</a></li></ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul><li><a href="#/why-ntt-data">Why NTT DATA</a></li><li><a href="#/insights">Insights</a></li><li><a href="#/contact">Contact</a></li><li><a href="#/privacy">Privacy notice</a></li></ul>
      </div>
    </div>
    <div class="legal">
      <p>Design mock prepared by Pixels and Ink Ltd for review by NTT DATA Business Solutions Ltd. Not a published NTT DATA website. The NTT DATA logo, the ServiceNow partner badge and product names are trademarks of their owners.</p>
      <p>Site concept {VERSION} · December 2026</p>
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
