"""Fill machine-readable fields of catalogue entries from their source catalogue record.

For every entry with a `source` block, read the publisher's own catalogue API
(CKAN package_show, Socrata views metadata, OpenDataSoft catalog) and fill:
name_fr, publisher, licence, formats, frequency, subjects and metadata_modified.
Curated values already in the YAML are kept unless --refresh is given
(metadata_modified and formats are always refreshed).

Usage: python scripts/enrich.py [--refresh]
"""
from __future__ import annotations

import re
import sys
import time

from common import catalog_files, load_file, load_vocab, save_file, session

S = session()
LICENCE_IDS = {l["id"] for l in load_vocab("licences")}
FREQ_CODES = {f["code"] for f in load_vocab("frequencies")}
SUBJECT_CODES = {s["code"] for s in load_vocab("subjects")}

# Free-text licence names seen on provincial/municipal portals -> vocabulary IDs
LICENCE_HINTS = [
    ("alberta", "ab-ogla"), ("british columbia", "bc-oglbc"), ("ontario", "on-oglo"),
    ("nova scotia", "ns-oglns"), ("new brunswick", "nb-oglnb"), ("yukon", "yk-oglyk"),
    ("northwest territories", "nwt-tno"), ("prince edward", "pei-oglpei"),
    ("newfoundland", "nl-oglnl"), ("manitoba", "mb-omb"), ("saskatchewan", "sk-suudl"),
    ("government licence - canada", "ca-ogl-lgo"), ("government licence – canada", "ca-ogl-lgo"),
    # non-commercial variants first: "CC BY-NC 4.0" also contains "cc by"
    ("by-nc-nd", "cc-by-nc-nd-4.0"), ("by nc nd", "cc-by-nc-nd-4.0"), ("by-nc", "cc-by-nc-4.0"), ("by nc", "cc-by-nc-4.0"),
    ("cc0", "cc0-1.0"), ("publicdomain/zero", "cc0-1.0"), ("by-sa", "cc-by-sa-4.0"), ("by sa", "cc-by-sa-4.0"), ("pddl", "pddl-1.0"), ("public domain dedication", "pddl-1.0"),
    ("cc-by", "cc-by-4.0"), ("cc by", "cc-by-4.0"), ("creative commons", "cc-by-4.0"),
    ("toronto", "municipal-ogl"), ("vancouver", "municipal-ogl"), ("calgary", "municipal-ogl"),
    ("edmonton", "municipal-ogl"), ("winnipeg", "municipal-ogl"), ("city", "municipal-ogl"),
]

FREQ_WORDS = {
    "daily": "P1D", "weekly": "P1W", "biweekly": "P2W", "monthly": "P1M", "quarterly": "P3M",
    "semiannually": "P6M", "semi-annually": "P6M", "biannually": "P6M", "annually": "P1Y", "yearly": "P1Y",
    "annual": "P1Y", "realtime": "realtime", "real-time": "realtime", "real time": "realtime",
    "continual": "continual", "continuous": "continual", "as needed": "as_needed", "as_needed": "as_needed",
    "asneeded": "as_needed", "irregular": "irregular", "never": "not_planned", "not planned": "not_planned",
    "unknown": "unknown", "other": "unknown", "hourly": "realtime", "every 5 minutes": "realtime",
    "quotidien": "P1D", "quotidienne": "P1D", "hebdomadaire": "P1W", "mensuel": "P1M", "mensuelle": "P1M",
    "trimestriel": "P3M", "trimestrielle": "P3M", "annuel": "P1Y", "annuelle": "P1Y", "temps réel": "realtime",
    "irrégulier": "irregular", "au besoin": "as_needed", "ponctuelle": "as_needed", "aucune": "not_planned",
}



def fit(title, limit):
    """Keep catalogue titles within the schema's length limits: drop a trailing
    parenthetical first, then cut at a word boundary."""
    if not title or len(title) <= limit:
        return title
    title = re.sub(r"\s*\([^()]*\)\s*$", "", title).strip()
    if len(title) <= limit:
        return title
    return title[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:–-") + "…"

def map_licence(*texts) -> str | None:
    for t in texts:
        if not t:
            continue
        if t in LICENCE_IDS:
            return t
        low = t.lower()
        for hint, lid in LICENCE_HINTS:
            if hint in low:
                return lid
    return None


def map_freq(value) -> str | None:
    if not value:
        return None
    if value in FREQ_CODES:
        return value
    return FREQ_WORDS.get(str(value).strip().lower())


def clean_formats(fmts) -> list[str]:
    seen = []
    for f in fmts:
        f = (f or "").strip().upper().lstrip(".")
        f = {"OTHER": "", "HTML": "", "WEB APP": "", "DOC": "", "": ""}.get(f, f)
        if f and f not in seen:
            seen.append(f)
    if not seen and any((f or "").strip().upper() == "HTML" for f in fmts):
        seen = ["HTML (links to files)"]
    return seen[:8]


def ckan(entry):
    src = entry["source"]
    r = S.get(f"{src['endpoint']}/package_show", params={"id": src["id"]}, timeout=60)
    r.raise_for_status()
    d = r.json()["result"]
    tt = d.get("title_translated") or {}
    org = (d.get("organization") or {}).get("title") or ""
    publisher = (d.get("org_title_at_publication") or {}).get("en") if isinstance(d.get("org_title_at_publication"), dict) else None
    publisher = publisher or org.split("|")[0].strip()
    freq = (d.get("frequency") or d.get("record_update_frequency") or d.get("update_frequency")
            or d.get("updatefrequency") or d.get("refresh_rate"))
    licence = map_licence(d.get("license_id"), d.get("license_title"), d.get("license_url"))
    if licence == "cc-by-4.0" and "donneesquebec" in src["endpoint"]:
        licence = "qc-cc-by"
    fmts = clean_formats([res.get("format") for res in d.get("resources", [])])
    return {
        "name": fit(tt.get("en") or d.get("title"), 160),
        "name_fr": fit(tt.get("fr") or (d.get("title") if "donneesquebec" in src["endpoint"] or "montreal" in src["endpoint"] else None), 200),
        "publisher": publisher,
        "licence": licence,
        "formats": fmts,
        "frequency": map_freq(freq),
        "subjects": [s for s in ([d["subject"]] if isinstance(d.get("subject"), str) else (d.get("subject") or []))
                     if s in SUBJECT_CODES],
        "metadata_modified": (d.get("metadata_modified") or "")[:10],
    }


def socrata(entry):
    src = entry["source"]
    r = S.get(f"{src['endpoint']}/api/views/{src['id']}.json", timeout=60)
    r.raise_for_status()
    d = r.json()
    cf = (d.get("metadata") or {}).get("custom_fields") or {}
    freq = lic = None
    for gname, group in cf.items():
        for k, v in group.items():
            if "frequency" in k.lower() or "frequency" in gname.lower():
                freq = freq or v
            if k.lower() in ("licence", "license") or gname.lower() in ("licence", "license"):
                lic = lic or v
    lic = lic or (d.get("license") or {}).get("name") or d.get("licenseId")
    modified = d.get("rowsUpdatedAt") or d.get("viewLastModified")
    return {
        "name": d.get("name"),
        "publisher": d.get("attribution"),
        "licence": map_licence(lic),
        "formats": ["CSV", "JSON", "API (SODA)"] + (["GEOJSON"] if d.get("viewType") == "geo" or "geo" in (d.get("displayType") or "") else []),
        "frequency": map_freq(freq),
        "metadata_modified": time.strftime("%Y-%m-%d", time.gmtime(modified)) if modified else None,
    }


def opendatasoft(entry):
    src = entry["source"]
    r = S.get(f"{src['endpoint']}/api/explore/v2.1/catalog/datasets/{src['id']}", timeout=60)
    r.raise_for_status()
    m = r.json()["metas"]["default"]
    return {
        "name": m.get("title"),
        "publisher": m.get("publisher"),
        "licence": map_licence(m.get("license")),
        "formats": ["CSV", "JSON", "GEOJSON", "API (ODS)"],
        "frequency": map_freq(((r.json().get("metas") or {}).get("dcat") or {}).get("accrualperiodicity")),
        "metadata_modified": (m.get("modified") or "")[:10],
    }


def inherit_from_portals(all_entries):
    """Records whose catalogue omits publisher or licence inherit them from their parent portal."""
    from urllib.parse import urlparse
    portals = {}
    for e in all_entries:
        if e.get("type") == "portal":
            for u in (e.get("url"), (e.get("harvest") or {}).get("endpoint")):
                if u:
                    portals.setdefault(urlparse(u).netloc, e)
    changed = False
    for e in all_entries:
        if "source" not in e:
            continue
        parent = portals.get(urlparse(e["source"]["endpoint"]).netloc)
        if parent and parent["id"] != e["id"]:
            for k in ("publisher", "licence", "licence_url"):
                if not e.get(k) and parent.get(k):
                    e[k] = parent[k]
                    changed = True
            if e.get("licence") == "municipal-ogl" and not e.get("licence_url") and parent.get("licence_url"):
                e["licence_url"] = parent["licence_url"]
                changed = True
        if not e.get("frequency"):
            e["frequency"] = "unknown"
            changed = True
    return changed


HANDLERS = {"ckan": ckan, "socrata": socrata, "opendatasoft": opendatasoft}
ALWAYS = {"metadata_modified", "formats"}


def main(refresh: bool):
    failures = 0
    files = {path: load_file(path) for path in catalog_files()}
    for path, entries in files.items():
        changed = False
        for e in entries:
            if "source" not in e:
                continue
            try:
                got = HANDLERS[e["source"]["platform"]](e)
            except Exception as exc:  # noqa: BLE001 - report and continue
                failures += 1
                print(f"  ! {e['id']}: {exc}", file=sys.stderr)
                continue
            for k, v in got.items():
                if v in (None, "", []):
                    continue
                if k == "subjects" and e.get("subjects"):
                    # keep the curated primary subject first; add the publisher's own codes after it
                    v = e["subjects"] + [s for s in v if s not in e["subjects"]]
                if k in ALWAYS or k == "subjects" or refresh or k not in e or e[k] in (None, "", []):
                    if e.get(k) != v:
                        e[k] = v
                        changed = True
            time.sleep(0.15)
        files[path] = (entries, changed)
    flat = [e for entries, _ in files.values() for e in entries]
    inherit_from_portals(flat)  # mutates in place
    for path, (entries, _) in files.items():
        save_file(path, entries)
    print(f"enrich finished, {failures} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main("--refresh" in sys.argv))
