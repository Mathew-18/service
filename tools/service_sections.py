"""Static sections shared by the service catalogue. Individual legacy sections remain editable HTML."""
from html import escape as e
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "data/service-catalogue.json").read_text())
LEADS = {
    "directory": "Studio worktable with a building model, plans and material samples",
    "construction": "Concrete frame and masonry of a home under construction",
    "office": "Open-plan workplace with coordinated lighting and workstations",
    "renovation": "Residential interior during refurbishment",
    "interiors": "Furnished living space with layered lighting and natural materials",
    "carpentry": "Fitted timber cabinetry and detailed joinery",
    "partitions": "Glazed internal walls separating workplace zones",
    "vinyl": "Wood-look vinyl floor across a sunlit room",
    "painting": "Interior wall being prepared and painted",
}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def photo(key, stem, alt, hero=False):
    path = f"../assets/images/services/{key}/{stem}"
    sizes = "(min-width: 992px) 52vw, 100vw" if hero else "(min-width: 992px) 32vw, (min-width: 660px) 47vw, 100vw"
    width = 864 if stem == "lead" else 400
    small = 432 if stem == "lead" else 240
    height = 432 if stem == "lead" else 400
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    return (f'<img src="{path}.webp" srcset="{path}-small.webp {small}w, {path}.webp {width}w" '
            f'sizes="{sizes}" alt="{e(alt)}" width="{width}" height="{height}" decoding="async" {load}>')


def hero(key=None):
    entry = CATALOG.get(key, {})
    name = entry.get("name", "All Services")
    title = entry.get("title", "Building, fitting out and finishing spaces")
    intro = entry.get("intro", "Explore eight services for homes and workplaces. Start with a complete build or go straight to the trade your space needs.")
    dest = "#scope" if key else "#detailed"
    crumb = '<a href="All_services.html">All Services</a> / ' if key else ''
    lead = key or "directory"
    return f'''<section id="hero" class="hero service-hero">
      <canvas id="heroCanvas" aria-hidden="true"></canvas>
      <div class="service-wrap service-hero-grid"><div class="service-copy">
        <nav class="service-crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a> / {crumb}<span aria-current="page">{e(name)}</span></nav>
        <h1>{e(name)}</h1><p class="service-deck">{e(title)}</p><p>{e(intro)}</p>
        <div class="service-actions"><a class="service-primary" href="{dest}">{"Explore the scope" if key else "Browse services"} <span aria-hidden="true">↓</span></a>
        <a class="service-text-link" href="{'#contact' if key else '../Contact/contact.html#contact'}">Discuss your project →</a></div>
      </div><figure>{photo(lead,"lead",LEADS[lead],True)}<figcaption>Representative service imagery · AI-generated</figcaption></figure></div></section>'''


def section(identifier, title, inside, tint=False):
    return (f'<section id="{identifier}" class="service-section{" service-tint" if tint else ""}">'
            f'<div class="service-wrap"><h2>{e(title)}</h2>{inside}</div></section>')


def directory():
    cards = []
    for key, item in CATALOG.items():
        name = e(item["name"])
        anchor = ' id="flooring"' if key == "vinyl" else ""
        preview = " · ".join(e(x["name"]) for x in item["items"][:3])
        cards.append(f'''<article class="service-card"{anchor}><div class="service-frame">{photo(key,"lead",LEADS[key])}</div>
          <div><h3><a href="{item["page"]}">{name}</a></h3><p>{e(item["intro"])}</p><p class="service-preview">{preview}</p>
          <a class="service-text-link" href="{item["page"]}" aria-label="View details for {name}">View Details →</a></div></article>''')
    return section("detailed","Explore our services",'<div class="service-directory">'+''.join(cards)+'</div>')


def scope(key):
    item = CATALOG[key]
    cards = []
    for sub in item["items"]:
        title, desc = sub["name"], sub["description"]
        stem = slug(title)
        alt = sub.get("alt",title)
        cards.append(f'''<article class="service-card" id="scope-{stem}">
          <div class="service-frame">{photo(key,stem,alt)}</div>
          <div><h3>{e(title)}</h3><p>{e(desc)}</p></div></article>''')
    return section("scope",item["focus"],'<div class="service-grid">'+''.join(cards)+'</div>')


def method(key=None):
    steps = CATALOG[key]["method"] if key else ["Describe your property and priorities","Review the site and define the scope","Coordinate materials, access and the sequence of work","Review the finished work together"]
    return section("work-approach","How the work comes together",
                   '<ol class="service-sequence">'+''.join(f'<li>{e(step)}</li>' for step in steps)+'</ol>',True)


def questions(key):
    return section("service-questions","Planning questions",''.join(
        f'<details class="service-question"><summary>{e(q["question"])}</summary><p>{e(q["answer"])}</p></details>'
        for q in CATALOG[key]["faq"]))


def related(key):
    links = ''.join(f'<a href="{CATALOG[k]["page"]}">{e(CATALOG[k]["name"])} →</a>' for k in CATALOG[key]["related"])
    return section("related-services","Related services",f'<nav class="service-related" aria-label="Related services">{links}</nav>')


def render_regions(source, page, replace):
    if page == "services/All_services.html":
        source = replace(source, "service-hero", hero())
        source = replace(source, "service-directory", directory())
        return replace(source, "service-method", method())
    key = next(k for k, v in CATALOG.items() if "services/" + v["page"] == page)
    for name, fn in [("hero",hero),("scope",scope),("method",method),("questions",questions),("related",related)]:
        source = replace(source, "service-"+name, fn(key))
    return source
