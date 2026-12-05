"""Validate the catalogue and generate README.md, docs/*.md and site/catalog.json (read by site/index.html).

Validation (exit code 1 on any error):
  * every entry passes schema/entry.schema.json
  * ids are unique; licence, subject and frequency codes exist in data/vocab
  * no two entries point at the same resource (normalised url or also_listed_at)
  * municipal entries name their place; open-licence-less entries explain why

Usage: python scripts/build.py [--check]   (--check validates without writing files)
"""
from __future__ import annotations

import collections
import datetime as dt
import json
import sys

import jsonschema

from common import (GENERATED_DIR, REGIONS, ROOT, SCHEMA_PATH, TYPE_LABELS, load_catalog, load_vocab,
                    norm_url, read_json)

REPO = "https://github.com/saad-git-007/canada-open-data"
SUBJECTS = {s["code"]: s for s in load_vocab("subjects")}
FREQS = {f["code"]: f for f in load_vocab("frequencies")}
LICENCES = {l["id"]: l for l in load_vocab("licences")}
LEVEL_LABELS = {"federal": "Federal", "provincial": "Provincial", "territorial": "Territorial", "municipal": "Municipal",
                "regional": "Regional", "indigenous": "Indigenous", "public-institution": "Public institution"}
FREQ_GROUPS = [  # (key, label, frequency codes, what it means)
    ("live", "Live and real-time", {"realtime", "continual"}, "streams, live APIs and feeds updated continuously or within minutes"),
    ("daily", "Daily", {"P1D"}, "refreshed every day"),
    ("weekly", "Weekly", {"P0.33W", "P0.5W", "P1W", "P2W"}, "refreshed one to three times a week, or every two weeks"),
    ("monthly", "Monthly", {"P0.5M", "P1M", "P2M"}, "refreshed twice a month, monthly or every two months"),
    ("quarterly", "Quarterly", {"P3M", "P4M"}, "refreshed every three or four months"),
    ("yearly", "Yearly", {"P6M", "P1Y"}, "refreshed once or twice a year"),
    ("multi-year", "Every few years", {"P2Y", "P3Y", "P4Y", "P5Y"}, "surveys and censuses repeated every two to five years"),
    ("as-needed", "As needed or irregular", {"as_needed", "irregular"}, "updated when the publisher has new data"),
    ("static", "Not updated", {"not_planned"}, "historical or one-off releases"),
    ("unknown", "Not stated", {"unknown"}, "the publisher does not state a schedule"),
]
SEARCH_URL = "https://saad-git-007.github.io/canada-open-data/"


def freq_group(e):
    return next(g for g in FREQ_GROUPS if e["frequency"] in g[2])


STATUS_MARK = {"ok": "✓", "redirected": "↪", "blocked": "⊘", "broken": "✗", "timeout": "…", "error": "!"}


# ----------------------------------------------------------------------------- validation
def validate(cat: list[dict]) -> list[str]:
    errors = []
    schema = json.loads(SCHEMA_PATH.read_text())
    validator = jsonschema.Draft202012Validator(schema)
    ids = collections.Counter(e["id"] for e in cat)
    errors += [f"duplicate id: {i}" for i, n in ids.items() if n > 1]
    seen: dict[str, str] = {}
    for e in cat:
        clean = {k: v for k, v in e.items() if not k.startswith("_")}
        for err in validator.iter_errors(clean):
            errors.append(f"{e['id']} ({e['_file']}): {'/'.join(map(str, err.path)) or '.'}: {err.message}")
        if e.get("licence") not in LICENCES:
            errors.append(f"{e['id']}: unknown licence {e.get('licence')!r}")
        if e.get("frequency") not in FREQS:
            errors.append(f"{e['id']}: unknown frequency {e.get('frequency')!r}")
        if e.get("jurisdiction", {}).get("level") in ("municipal", "regional") and not e["jurisdiction"].get("place"):
            errors.append(f"{e['id']}: municipal/regional entry needs jurisdiction.place")
        if LICENCES.get(e.get("licence"), {}).get("open") is False and not e.get("openness_note") and e["licence"] not in ("terms-of-use", "cc-by-nc-4.0", "cc-by-nc-nd-4.0"):
            errors.append(f"{e['id']}: non-open licence needs openness_note")
        for u in [e.get("url", "")] + e.get("also_listed_at", []):
            k = norm_url(u)
            if k in seen and seen[k] != e["id"]:
                errors.append(f"duplicate resource: {e['id']} and {seen[k]} both point at {u}")
            seen[k] = e["id"]
    return errors


# ----------------------------------------------------------------------------- helpers
def esc(s: str) -> str:
    return (s or "").replace("|", "\\|").replace("\n", " ")


def region_name(code):
    return REGIONS[code][0]


def where(e):
    j = e["jurisdiction"]
    if j.get("place"):
        return f"{j['place']}, {j['region']}" if j["region"] != "CA" else j["place"]
    return "Canada" if j["region"] == "CA" else region_name(j["region"])


def licence_cell(e):
    lic = LICENCES[e["licence"]]
    url = e.get("licence_url") or lic["url"]
    short = {"ca-ogl-lgo": "OGL-Canada", "statcan-ol": "StatCan Open", "ab-ogla": "OGL-AB", "bc-oglbc": "OGL-BC",
             "on-oglo": "OGL-ON", "ns-oglns": "OGL-NS", "nb-oglnb": "OGL-NB", "nl-oglnl": "OGL-NL", "pei-oglpei": "OGL-PE",
             "yk-oglyk": "OGL-YT", "nwt-tno": "OGL-NT", "mb-omb": "OpenMB", "sk-suudl": "SK Unrestricted",
             "qc-cc-by": "CC BY 4.0 (QC)", "cc-by-4.0": "CC BY 4.0", "municipal-ogl": "City OGL", "terms-of-use": "Terms of use ⚠",
             "restricted": "Restricted ⚠", "mixed": "Mixed", "ca-cihi-icis": "OGL-CIHI", "ca-rflo-drlf": "Federal Laws Order",
             "ca-odla-aldg": "OCL Open Data", "odbl-1.0": "ODbL", "pddl-1.0": "PDDL", "cc0-1.0": "CC0", "cc-by-sa-4.0": "CC BY-SA 4.0",
             "cc-by-nc-4.0": "CC BY-NC 4.0 ⚠", "cc-by-nc-nd-4.0": "CC BY-NC-ND 4.0 ⚠"}.get(e["licence"], lic["name"])
    return f"[{short}]({url})"


def access_cell(e):
    fmts = ", ".join(e["formats"][:4])
    freq = FREQS[e["frequency"]]["en"]
    key = {"free-key": " · free key", "account": " · account", "application": " · application"}.get(e["auth"], "")
    return f"{esc(fmts)} · {freq}{key}"


def status_cell(e):
    v = e.get("verified")
    if not v:
        return "–"
    via = {"browser": " (browser)", "manual": f" (manual {v['date']})", "statcan-wds": " (WDS)"}.get(v.get("via"), "")
    return f"{STATUS_MARK[v['status']]}{via}"


def row(e, show_where=True):
    name = f"**[{esc(e['name'])}]({e['url']})**"
    if e.get("docs_url"):
        name += f" ([docs]({e['docs_url']}))"
    cells = [name, esc(e["description"])]
    if show_where:
        cells.append(esc(where(e)))
    cells += [TYPE_LABELS[e["type"]], licence_cell(e), access_cell(e), status_cell(e)]
    return "| " + " | ".join(cells) + " |"


def table(entries, show_where=True):
    head = ["Name", "What it is"] + (["Where"] if show_where else []) + ["Type", "Licence", "Formats · updates", "Link"]
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    out += [row(e, show_where) for e in entries]
    return "\n".join(out)


def anchor(text):
    return "".join(c for c in text.lower().replace(" ", "-") if c.isalnum() or c == "-")


def sort_key(e):
    lvl = ["federal", "public-institution", "indigenous", "provincial", "territorial", "regional", "municipal"]
    return (lvl.index(e["jurisdiction"]["level"]), e["jurisdiction"]["region"], e["jurisdiction"].get("place", ""), e["name"].lower())


LEGEND = ("**Link column** (checked {date}): ✓ reachable · ↪ redirects to another site · "
          "⊘ still behind a human-verification page · ✗ broken · … timed out · ! connection error. "
          "Each link is tried over plain HTTP first. Statistics Canada tables are confirmed through Statistics Canada's Web Data Service (WDS). "
          "Anything still unconfirmed is opened in a real Chromium without a WebDriver (browser). "
          "Links that only a person could confirm show the date of that check (manual). "
          "**Licence**: ⚠ marks sources that are public but not under an open licence; read the linked terms before reuse.")


# ----------------------------------------------------------------------------- pages
TILES = [("YT", 1, 0), ("NT", 2, 0), ("NU", 3, 0), ("NL", 7, 0), ("BC", 0, 1), ("AB", 1, 1), ("SK", 2, 1), ("MB", 3, 1),
         ("ON", 4, 1), ("QC", 5, 1), ("PE", 7, 1), ("NB", 6, 2), ("NS", 7, 2)]


def build_banner(cat) -> str:
    """A tile map of Canada sized by entries per province or territory, as a static SVG banner."""
    n = collections.Counter(e["jurisdiction"]["region"] for e in cat)
    mx = max(v for k, v in n.items() if k != "CA")
    W, H, size, gap, x0, y0 = 1280, 360, 68, 8, 650, 52
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
           f'aria-label="Canada Open Data: tile map of entries per province and territory">',
           '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f2a36"/>'
           '<stop offset="1" stop-color="#13242e"/></linearGradient></defs>',
           f'<rect width="{W}" height="{H}" rx="18" fill="url(#g)"/>',
           '<g font-family="Segoe UI, Helvetica Neue, Arial, sans-serif">',
           '<text x="56" y="132" fill="#ffffff" font-size="58" font-weight="800" letter-spacing="-1.5">Canada Open Data</text>',
           '<text x="58" y="180" fill="#bfe3ee" font-size="22">Public data from every level of government,</text>',
           '<text x="58" y="210" fill="#bfe3ee" font-size="22">verified link by link, every week.</text>']
    stats = [(str(len(cat)), "entries"), (str(sum(e["type"] == "portal" for e in cat)), "portals"),
             (str(sum(e["type"] == "api" for e in cat)), "APIs"), ("13", "provinces and territories")]
    x = 58
    for v, lab in stats:
        out.append(f'<text x="{x}" y="276" fill="#ffffff" font-size="34" font-weight="800">{v}</text>')
        out.append(f'<text x="{x}" y="302" fill="#7fc3d9" font-size="15">{lab}</text>')
        x += 64 + max(len(v) * 20, len(lab) * 8)
    for code, cx, cy in TILES:
        k = n.get(code, 0)
        t = (k / mx) ** 0.5
        r = int(0xbf + (0x2b - 0xbf) * t); g = int(0xe3 + (0x7a - 0xe3) * t); b = int(0xee + (0x99 - 0xee) * t)
        fill = f"#{r:02x}{g:02x}{b:02x}"
        ink = "#ffffff" if t > 0.55 else "#13242e"
        px, py = x0 + cx * (size + gap), y0 + cy * (size + gap)
        out.append(f'<rect x="{px}" y="{py}" width="{size}" height="{size}" rx="8" fill="{fill}"/>')
        out.append(f'<text x="{px + 10}" y="{py + 26}" fill="{ink}" font-size="20" font-weight="800">{code}</text>')
        out.append(f'<text x="{px + size - 10}" y="{py + size - 12}" fill="{ink}" font-size="18" font-weight="600" text-anchor="end">{k}</text>')
    px, py = x0, y0 + 2 * (size + gap)
    out.append(f'<rect x="{px}" y="{py}" width="{size * 2 + gap}" height="{size}" rx="8" fill="none" stroke="#7fc3d9" stroke-width="2"/>')
    out.append(f'<text x="{px + 12}" y="{py + 28}" fill="#bfe3ee" font-size="17" font-weight="700">Canada-wide</text>')
    out.append(f'<text x="{px + size * 2 + gap - 12}" y="{py + size - 12}" fill="#ffffff" font-size="22" font-weight="800" text-anchor="end">{n.get("CA", 0)}</text>')
    out.append(f'<text x="{x0}" y="{H - 22}" fill="#7fc3d9" font-size="14">Entries per province and territory</text>')
    out.append('</g></svg>')
    return "\n".join(out) + "\n"


def build_readme(cat, cov, link_date):
    data = [e for e in cat if e["type"] != "portal"]
    portals = sorted([e for e in cat if e["type"] == "portal"], key=sort_key)
    by_subject = collections.defaultdict(list)
    for e in data:
        by_subject[e["subjects"][0]].append(e)
    counts = collections.Counter(e["type"] for e in cat)
    status = collections.Counter(e.get("verified", {}).get("status") for e in cat)
    open_share = sum(1 for e in cat if LICENCES[e["licence"]]["open"]) / len(cat)
    places = len({e["jurisdiction"].get("place") for e in cat if e["jurisdiction"].get("place")})
    top = cov.get("ogp_top_downloads", {}) if cov else {}
    J = lambda code: [e for e in cat if e["jurisdiction"]["region"] == code]  # noqa: E731
    def badge(label, msg, color):
        enc = lambda s: str(s).replace("-", "--").replace(" ", "%20")  # noqa: E731 - shields.io escaping
        return f"https://img.shields.io/badge/{enc(label)}-{enc(msg)}-{color}"

    L = []
    L += ['<div align="center">', "",
          '<img src="docs/assets/banner.svg" alt="Canada Open Data: public data from every level of government, verified link by link" width="100%">',
          "",
          f"### A curated, verifiable catalogue of {len(cat):,} Canadian public data sources",
          "",
          "Portals, live APIs and the most-used datasets from federal, provincial, territorial and municipal governments.",
          "Each entry records its publisher, licence, formats, update frequency and the date its link was checked.",
          "",
          f"[![Weekly verification]({REPO}/actions/workflows/weekly.yml/badge.svg)]({REPO}/actions/workflows/weekly.yml) "
          f"![Entries]({badge('entries', len(cat), '1f6feb')}) "
          f"![Links verified]({badge('links verified', link_date, '2ea44f')}) "
          f"![Open licence]({badge('open licence', str(round(open_share * 100)) + '%25', '0e8a16')}) "
          f"[![Data: CC0](https://img.shields.io/badge/data-CC0-lightgrey)](data/LICENSE.md) "
          f"[![Code: MIT](https://img.shields.io/badge/code-MIT-lightgrey)](LICENSE)",
          "",
          f"**[🔎 Search the catalogue]({SEARCH_URL})** · **[Browse by category](#the-catalogue)** · **[By province and territory](docs/by-province.md)** · "
          "**[By update frequency](docs/by-frequency.md)** · "
          "**[Coverage report](docs/coverage.md)** · **[JSON](site/catalog.json)** · **[Contribute](CONTRIBUTING.md)**",
          "", "</div>", ""]

    L += ["## At a glance", "",
          "| | |", "|---|---|",
          f"| **{len(cat):,}** entries in total | {counts['portal']} portals · {counts['api']} APIs · {counts['dataset']} datasets · {counts['bulk']} bulk downloads |",
          f"| **13 / 13** provinces and territories | plus {places} cities and regions |",
          f"| **{open_share:.0%}** openly licensed | the rest are clearly marked with their terms |",
          f"| **{status['ok']} / {len(cat)}** entry links confirmed | checked {link_date}; {status['blocked']} sit behind human-verification pages |"]
    if top:
        L.append(f"| **{top['covered_top100']} / 100** | of open.canada.ca's most-downloaded datasets are listed; the other {top['excluded_top100']} are excluded with a reason |")
    geo = cov.get("geo_top_popular") if cov else None
    if geo:
        L.append(f"| **{geo['covered']} / 100** | of GEO.ca's most-viewed geospatial records are listed; the other {geo['excluded']} are excluded with a reason |")
    L.append("")

    essentials = ["open-government-portal", "statcan-wds", "geo-ca", "msc-geomet-ogc-api", "bank-of-canada-valet", "census-2021-boundary-files"]
    ess = [next(e for e in cat if e["id"] == i) for i in essentials if any(e["id"] == i for e in cat)]
    L += ["## Start here", "", "Six national sources that answer most questions before you go deeper:", "",
          "| | Source | What you get |", "|---|---|---|"]
    for e in ess:
        L.append(f"| `{TYPE_LABELS[e['type']]}` | **[{esc(e['name'])}]({e['url']})** | {esc(e['description'])} |")
    L.append("")

    L += ["## Browse by province and territory", "",
          "| Region | Entries | Portals | APIs | Main portal |", "|---|--:|--:|--:|---|"]
    for code in [c for c in REGIONS if c != "CA"]:
        ents = J(code)
        main = next((e for e in sorted(ents, key=sort_key) if e["type"] == "portal"), None)
        link = f"[{esc(main['name'])}]({main['url']})" if main else "–"
        L.append(f"| [**{region_name(code)}**](docs/by-province.md#{anchor(region_name(code))}) | {len(ents)} | "
                 f"{sum(e['type'] == 'portal' for e in ents)} | {sum(e['type'] == 'api' for e in ents)} | {link} |")
    L.append(f"| **Canada-wide** | {len(J('CA'))} | {sum(e['type'] == 'portal' for e in J('CA'))} | {sum(e['type'] == 'api' for e in J('CA'))} | "
             "[Open Government Portal](https://open.canada.ca/en/open-data) |")
    L.append("")

    L += ["## Browse by update frequency", "",
          f"How often each source is refreshed, as stated in its publisher's own metadata. "
          f"[Search]({SEARCH_URL}) can filter by keyword and frequency together.", "",
          "| How often | Entries | APIs | Meaning |", "|---|--:|--:|---|"]
    for key, label, codes, meaning in FREQ_GROUPS:
        ents = [e for e in cat if e["frequency"] in codes]
        if ents:
            L.append(f"| [**{label}**](docs/by-frequency.md#{anchor(label)}) | {len(ents)} | "
                     f"{sum(e['type'] == 'api' for e in ents)} | {meaning} · [search]({SEARCH_URL}?freq={key}) |")
    L.append("")

    L += ["## How every entry is verified", "",
          "```mermaid", "flowchart LR",
          '  A["Portal catalogue APIs<br/>CKAN · Socrata · ODS · ArcGIS Hub"] --> B["Selection<br/>download and view statistics"]',
          '  B --> C["enrich.py<br/>metadata from the publisher record"]',
          '  C --> D["check_links.py<br/>HTTP · StatCan WDS"]',
          '  D --> E["browser_check.py<br/>real Chromium via nodriver"]',
          '  E --> F["build.py<br/>schema · vocabularies · duplicates"]',
          '  F --> G["README · province pages · JSON"]',
          '  H["harvest.py<br/>coverage vs portal APIs"] --> G',
          "```", "",
          "- **Raw sources, not other lists.** Federal datasets are chosen from the Open Government Portal's own download statistics, and city datasets from each portal's view counts.",
          "- **Publisher metadata.** French titles, publishers, licences, formats and update frequencies are read from each dataset's own catalogue record. Categories are the Government of Canada subject codes.",
          "- **Explicit licences.** IDs follow the federal licence registry. Public sources that are not openly licensed, such as Indigenous data governed by OCAP® principles, are labelled and explained.",
          "- **No duplicates.** Provincial and municipal records harvested into open.canada.ca are listed once, at their original publisher. The build fails if two entries point at the same resource.",
          "- **Checked every week.** Links are tried over HTTP, then in a real Chromium with no WebDriver ([nodriver](https://github.com/ultrafunkamsterdam/nodriver)). "
          "[lychee](https://github.com/lycheeverse/lychee) checks them independently. Verification challenges are never solved automatically; a person confirms those links and the date is recorded.",
          ""]

    L += ["## The catalogue", "", LEGEND.format(date=link_date), "",
          "| Category | Catégorie | Entries |", "|---|---|--:|",
          f"| [Portals and catalogues](#portals-and-catalogues) | Portails et catalogues | {len(portals)} |"]
    for code, ents in sorted(by_subject.items(), key=lambda kv: SUBJECTS[kv[0]]["en"]):
        L.append(f"| [{SUBJECTS[code]['en']}](#{anchor(SUBJECTS[code]['en'])}) | {SUBJECTS[code]['fr']} | {len(ents)} |")
    L += ["", "### Portals and catalogues", "", "Start here to search beyond this list. Each portal links to thousands of further datasets.", ""]
    for label, test in [("National and federal", lambda e: e["jurisdiction"]["region"] == "CA"),
                        ("Provincial and territorial", lambda e: e["jurisdiction"]["level"] in ("provincial", "territorial", "public-institution") and e["jurisdiction"]["region"] != "CA"),
                        ("Municipal and regional", lambda e: e["jurisdiction"]["level"] in ("municipal", "regional"))]:
        group = [e for e in portals if test(e)]
        if group:
            L += ["<details>", f"<summary><b>{label}</b> · {len(group)} portals</summary>", "", table(group), "", "</details>", ""]
    for code, ents in sorted(by_subject.items(), key=lambda kv: SUBJECTS[kv[0]]["en"]):
        s = SUBJECTS[code]
        apis = sum(e["type"] == "api" for e in ents)
        L += [f"### {s['en']}", "", "<details>",
              f"<summary><b>{len(ents)} entries</b>{f' · {apis} APIs' if apis else ''} · <i>{s['fr']}</i></summary>", "",
              table(sorted(ents, key=sort_key)), "", "</details>", ""]

    L += ["## Entry format", "",
          "Every source is one YAML record in [`data/catalog/`](data/catalog/), validated against [`schema/entry.schema.json`](schema/entry.schema.json):", "",
          "```yaml",
          "- id: toronto-dinesafe",
          "  name: Dinesafe™",
          "  description: DineSafe food premises inspections with infractions and outcomes.",
          "  url: https://open.toronto.ca/dataset/dinesafe/",
          "  type: dataset",
          "  publisher: City of Toronto",
          "  jurisdiction: {level: municipal, region: 'ON', place: Toronto}",
          "  subjects: [health_and_safety]",
          "  licence: municipal-ogl",
          "  formats: [XML, JSON, ZIP, CSV]",
          "  frequency: P1D",
          "  auth: none",
          "  verified: {date: 2026-12-01, status: ok, code: 200, via: http}",
          "```", "",
          "## Repository layout", "",
          "```text",
          "data/catalog/        one YAML file per jurisdiction (source of truth)",
          "data/vocab/          subjects, frequencies and licences",
          "data/curation/       exclusions and manual link checks, each with a reason or date",
          "data/generated/      link report and coverage measurements",
          "schema/              JSON Schema for an entry",
          "scripts/             enrich · check_links · browser_check · harvest · build",
          "docs/                generated province, frequency and coverage pages",
          "site/                search page (GitHub Pages) and the whole catalogue as catalog.json",
          "```", "",
          "Run it locally:", "",
          "```sh",
          "pip install -r requirements.txt",
          "python scripts/enrich.py && python scripts/check_links.py && python scripts/harvest.py && python scripts/build.py",
          "```", "",
          "## Contributing", "",
          "Suggest a source with the [issue form](../../issues/new/choose) or open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). "
          "The README is generated, so edit `data/catalog/` instead.", "",
          "## Licence", "",
          "Code: [MIT](LICENSE). Catalogue records: [CC0 1.0](data/LICENSE.md). Each listed source keeps its own licence, linked in its entry.", ""]
    return "\n".join(L)


def build_by_province(cat, link_date):
    L = ["# Canada open data by province and territory", "",
         "Generated from `data/catalog/`. National sources apply everywhere and are listed in the [main README](../README.md).", "",
         LEGEND.format(date=link_date), ""]
    regions = [c for c in REGIONS if c != "CA"]
    L.append(" · ".join(f"[{region_name(c)}](#{anchor(region_name(c))})" for c in regions))
    for code in regions:
        ents = [e for e in cat if e["jurisdiction"]["region"] == code]
        L += ["", f"## {region_name(code)}", "", f"*{REGIONS[code][1]}*"]
        prov = sorted([e for e in ents if e["jurisdiction"]["level"] not in ("municipal", "regional")], key=lambda e: (e["type"] != "portal", e["type"], e["name"].lower()))
        muni = sorted([e for e in ents if e["jurisdiction"]["level"] in ("municipal", "regional")], key=sort_key)
        if prov:
            L += ["", "### Provincial / territorial" if code not in ("YT", "NT", "NU") else "### Territorial", "", table(prov, show_where=False)]
        else:
            L += ["", "_No provincial or territorial entries yet._"]
        if muni:
            L += ["", "### Municipal and regional", ""]
            for place in sorted({e["jurisdiction"]["place"] for e in muni}):
                group = [e for e in muni if e["jurisdiction"]["place"] == place]
                L += [f"#### {place}", "", table(group, show_where=False), ""]
    return "\n".join(L) + "\n"


def build_by_frequency(cat, link_date):
    L = ["# Canada open data by update frequency", "",
         "Generated from `data/catalog/`. Frequencies come from each publisher's own catalogue record. "
         f"To combine a frequency with a keyword, province or subject, use the [search page]({SEARCH_URL}).", "",
         LEGEND.format(date=link_date), ""]
    groups = [(g, [e for e in cat if e["frequency"] in g[2]]) for g in FREQ_GROUPS]
    L += ["| How often | Entries | Meaning |", "|---|--:|---|"]
    L += [f"| [{g[1]}](#{anchor(g[1])}) | {len(ents)} | {g[3]} |" for g, ents in groups if ents]
    for (key, label, codes, meaning), ents in groups:
        if not ents:
            continue
        L += ["", f"## {label}", "", f"{len(ents)} entries, {meaning}. [Search these]({SEARCH_URL}?freq={key})", ""]
        by_subject = collections.defaultdict(list)
        for e in ents:
            by_subject[e["subjects"][0]].append(e)
        for code, sub in sorted(by_subject.items(), key=lambda kv: SUBJECTS[kv[0]]["en"]):
            L += ["<details>", f"<summary><b>{SUBJECTS[code]['en']}</b> · {len(sub)}</summary>", "",
                  table(sorted(sub, key=sort_key)), "", "</details>", ""]
    return "\n".join(L) + "\n"


def build_coverage(cat, cov):
    L = ["# Coverage", "", f"Measured {cov['generated']} by `scripts/harvest.py` against the portals' own catalogue APIs. "
         "These numbers come from the publishers, not from this project. They show how much each portal holds and how much of it this list features.", ""]
    L += ["## Portal sizes", "",
          "| Portal | Where | Platform | Datasets (API count) | Publishers | Featured here | Query |", "|---|---|---|---|---|---|---|"]
    for p in sorted(cov["portals"], key=lambda p: -(p["datasets"] or 0)):
        q = f"`{p['filter']}`" if p["filter"] else ""
        L.append(f"| {p['name']} | {'Canada' if p['region'] == 'CA' else region_name(p['region'])} | {p['platform']} | "
                 f"{p['datasets'] if p['datasets'] is not None else '–'} | {p['publishers'] or '–'} | {p['featured']} | {q} |")
    L += ["", "Notes:",
          "- Alberta's portal also holds about 35,000 publications. The count above is filtered to `type:opendata`.",
          "- Ontario's catalogue inventories about 3,000 records. The count above is filtered to `access_level:open`; the rest are listed as restricted or under review.",
          "- ArcGIS Hub portals report one publisher when the city publishes everything under one account."]
    j = cov.get("ogp_jurisdictions", {})
    if j:
        L += ["", "## What the national portal contains", "",
              f"open.canada.ca holds {sum(j.values()):,} records: {j.get('federal', 0):,} federal, {j.get('provincial', 0):,} provincial "
              f"(harvested from provincial portals) and {j.get('municipal', 0):,} municipal. Harvested copies are listed here at their original publisher."]
    L += ["", "## Largest federal-portal publishers", "",
          "Publishers ranked by record count on open.canada.ca, and how many entries here come from each.", "",
          "| Publisher | Records on open.canada.ca | Entries here |", "|---|---|---|"]
    for o in cov.get("ogp_top_publishers", [])[:30]:
        L.append(f"| {o['org']} | {o['records']:,} | {o['catalog_entries']} |")
    top = cov.get("ogp_top_downloads")
    if top:
        L += ["", "## Most downloaded federal datasets", "",
              f"Source: the portal's own [Open Government Analytics](https://open.canada.ca/data/en/dataset/2916fad5-ebcc-4c86-b0f3-4f619b29f412) "
              f"(top 100 per month), summed over {top['months'][0]} to {top['months'][-1]}. "
              f"**{top['covered_top100']} listed, {top['excluded_top100']} excluded with a reason, {top['missing_top100']} missing.** "
              "Exclusions live in `data/curation/exclusions.yaml`.", "",
              "| Rank | Dataset | Downloads (12 mo) | Status |", "|---|---|---|---|"]
        for t in top["datasets"]:
            st = f"listed as `{t['entry']}`" if t["entry"] else (f"excluded: {t['excluded']}" if t["excluded"] else "**missing**")
            L.append(f"| {t['rank']} | [{esc(t['title'])}](https://open.canada.ca/data/en/dataset/{t['id']}) | {t['downloads']:,} | {esc(st)} |")
    geo = cov.get("geo_top_popular")
    if geo:
        L += ["", "## Most viewed on GEO.ca", "",
              "Source: the [GEO.ca](https://geo.ca/) search API (`geocore.api.geo.ca`), sorted by its own popularity score. "
              "GEO.ca indexes the federal, provincial and territorial records of the Canadian Geospatial Data Infrastructure. "
              f"**{geo['covered']} listed, {geo['excluded']} excluded with a reason, {geo['missing']} missing.**", "",
              "| Rank | Record | Publisher | Status |", "|---|---|---|---|"]
        for t in geo["datasets"]:
            st = f"listed as `{t['entry']}`" if t["entry"] else (f"excluded: {t['excluded']}" if t["excluded"] else "**missing**")
            L.append(f"| {t['rank']} | [{esc(t['title'])}](https://app.geo.ca/en-ca/map-browser/record/{t['id']}) | {esc(t['publisher'])} | {esc(st)} |")
    return "\n".join(L) + "\n"


def build_json(cat, cov, link_date):
    out = []
    for e in sorted(cat, key=sort_key):
        r = {k: v for k, v in e.items() if not k.startswith("_") and k not in ("source", "harvest")}
        r["primary_subject"] = e["subjects"][0]
        r["open_licence"] = LICENCES[e["licence"]]["open"]
        r["licence_name"] = LICENCES[e["licence"]]["name"]
        r["licence_link"] = e.get("licence_url") or LICENCES[e["licence"]]["url"]
        r["frequency_label"] = FREQS[e["frequency"]]["en"]
        r["update_group"] = freq_group(e)[0]
        out.append(r)
    return {"generated": dt.date.today().isoformat(), "links_checked": link_date, "count": len(out),
            "subjects": SUBJECTS, "regions": {k: {"en": v[0], "fr": v[1]} for k, v in REGIONS.items()},
            "licences": LICENCES, "update_groups": [{"key": g[0], "label": g[1], "meaning": g[3]} for g in FREQ_GROUPS],
            "coverage": cov, "entries": out}


def main(check_only: bool) -> int:
    cat = load_catalog()
    errors = validate(cat)
    if errors:
        print(f"{len(errors)} validation errors:")
        for e in errors:
            print("  -", e)
        return 1
    print(f"validated {len(cat)} entries")
    if check_only:
        return 0
    report = read_json("link-report.json", {}) or {}
    link_date = report.get("checked", "never")
    cov = read_json("coverage.json", {}) or {}
    (ROOT / "README.md").write_text(build_readme(cat, cov, link_date), encoding="utf-8")
    (ROOT / "docs" / "assets").mkdir(parents=True, exist_ok=True)
    (ROOT / "docs" / "assets" / "banner.svg").write_text(build_banner(cat), encoding="utf-8")
    (ROOT / "docs" / "by-province.md").write_text(build_by_province(cat, link_date), encoding="utf-8")
    (ROOT / "docs" / "by-frequency.md").write_text(build_by_frequency(cat, link_date), encoding="utf-8")
    if cov:
        (ROOT / "docs" / "coverage.md").write_text(build_coverage(cat, cov), encoding="utf-8")
    (ROOT / "site").mkdir(exist_ok=True)
    (ROOT / "site" / "catalog.json").write_text(json.dumps(build_json(cat, cov, link_date), ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote README.md, docs/by-province.md, docs/by-frequency.md, docs/coverage.md, site/catalog.json")
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
