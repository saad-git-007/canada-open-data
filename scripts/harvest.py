"""Measure coverage against the portals' own catalogue APIs.

1. For every portal entry with a `harvest` block, ask its catalogue API how many
   datasets and publishers it holds (CKAN, Socrata, OpenDataSoft, ArcGIS Hub).
2. From the Open Government Portal, read the largest publishers and the
   jurisdiction split (federal / provincial / municipal records).
3. From the portal's own analytics dataset, rank the most downloaded federal
   datasets over the last 12 months and check how many this catalogue includes.

Writes data/generated/coverage.json. Usage: python scripts/harvest.py
"""
from __future__ import annotations

import collections
import csv
import datetime as dt
import io
import sys
from urllib.parse import urlparse

import yaml

from common import ROOT, load_catalog, session, write_json

S = session()
OGP = "https://open.canada.ca/data/api/action"
TOP100_CSV = ("https://open.canada.ca/data/dataset/2916fad5-ebcc-4c86-b0f3-4f619b29f412/resource/"
              "ba980e38-f110-466a-ad92-3ee0d5a60d49/download/opendataportal.siteanalytics.top100datasets.bilingual.csv")


def ckan_counts(endpoint, fq=""):
    params = {"rows": 0, "facet.field": '["organization"]', "facet.limit": -1}
    if fq:
        params["fq"] = fq
    r = S.get(f"{endpoint}/package_search", params=params, timeout=90)
    res = r.json()["result"]
    orgs = res.get("search_facets", {}).get("organization", {}).get("items", [])
    return res["count"], len(orgs) or None


def socrata_counts(endpoint):
    domain = urlparse(endpoint).netloc
    r = S.get("https://api.us.socrata.com/api/catalog/v1", params={"domains": domain, "only": "datasets", "limit": 1}, timeout=90)
    total = r.json()["resultSetSize"]
    f = S.get(f"https://api.us.socrata.com/api/catalog/v1/domains/{domain}/facets", params={"only": "datasets"}, timeout=90)
    pubs = None
    if f.ok:
        for facet in f.json():
            if facet.get("facet") in ("attribution",):
                pubs = len(facet.get("values", []))
    return total, pubs


def ods_counts(endpoint):
    r = S.get(f"{endpoint}/api/explore/v2.1/catalog/datasets", params={"limit": 1}, timeout=90)
    total = r.json()["total_count"]
    f = S.get(f"{endpoint}/api/explore/v2.1/catalog/facets", params={"facet": "publisher"}, timeout=90)
    pubs = None
    if f.ok:
        for facet in f.json().get("facets", []):
            if facet["name"] == "publisher":
                pubs = len(facet["facets"])
    return total, pubs


def hub_counts(endpoint):
    url = f"{endpoint}/api/search/v1/collections/dataset/items"
    r = S.get(url, params={"limit": 100}, timeout=90)
    j = r.json()
    total = j.get("numberMatched")
    sources = set()
    start, pages = 1, 0
    while True:
        for feat in j.get("features", []):
            p = feat.get("properties", {})
            sources.add(p.get("source") or p.get("owner"))
        pages += 1
        nxt = next((l["href"] for l in j.get("links", []) if l.get("rel") == "next"), None)
        if not nxt or pages >= 30:
            break
        j = S.get(nxt, timeout=90).json()
    sources.discard(None)
    return total, len(sources) or None


GEOCORE = "https://geocore.api.geo.ca/geo"
GEO_WORLD = {"north": 90, "east": 180, "south": -90, "west": -180, "keyword": "", "lang": "en"}


def geocore_page(start, size=50, sort="popularity-desc"):
    r = S.get(GEOCORE, params={**GEO_WORLD, "min": start, "max": start + size - 1, "sort": sort}, timeout=120)
    r.raise_for_status()
    return r.json().get("Items", [])


def geocore_counts(endpoint):
    items = geocore_page(1, 1)
    return (int(items[0]["total"]) if items else 0), None


COUNTERS = {"ckan": lambda h: ckan_counts(h["endpoint"], h.get("fq", "")), "socrata": lambda h: socrata_counts(h["endpoint"]),
            "opendatasoft": lambda h: ods_counts(h["endpoint"]), "arcgis-hub": lambda h: hub_counts(h["endpoint"]),
            "geocore": lambda h: geocore_counts(h["endpoint"])}


def host(u):
    return urlparse(u).netloc.lower().removeprefix("www.")


def main():
    cat = load_catalog()
    out = {"generated": dt.date.today().isoformat(), "portals": [], "errors": []}

    # 1. portal sizes vs. what this catalogue features from each portal
    for e in cat:
        h = e.get("harvest")
        if not h:
            continue
        hosts = {host(e["url"]), host(h["endpoint"])}
        featured = [x["id"] for x in cat if x is not e and x.get("type") != "portal" and (
            host(x["url"]) in hosts or (x.get("source") and host(x["source"]["endpoint"]) in hosts)
            or any(host(u).endswith(tuple("." + h for h in hosts)) for u in x.get("also_listed_at", [])))]
        row = {"id": e["id"], "name": e["name"], "region": e["jurisdiction"]["region"], "level": e["jurisdiction"]["level"],
               "platform": h["platform"], "api": h["endpoint"], "filter": h.get("fq", ""), "featured": len(featured)}
        try:
            row["datasets"], row["publishers"] = COUNTERS[h["platform"]](h)
        except Exception as exc:  # noqa: BLE001
            row["datasets"] = row["publishers"] = None
            out["errors"].append(f"{e['id']}: {exc}")
        out["portals"].append(row)
        print(f"{row['id']:32} {row['platform']:12} datasets={row['datasets']} publishers={row['publishers']} featured={row['featured']}")

    # 2. Open Government Portal: jurisdiction split and the largest publishers
    r = S.get(f"{OGP}/package_search", params={"rows": 0, "facet.field": '["jurisdiction","organization"]', "facet.limit": 40}, timeout=90).json()["result"]
    facets = r["search_facets"]
    out["ogp_jurisdictions"] = {i["name"]: i["count"] for i in facets["jurisdiction"]["items"]}
    pubs_in_catalog = collections.Counter(x.get("publisher", "").lower() for x in cat)
    top_orgs = []
    for i in sorted(facets["organization"]["items"], key=lambda i: -i["count"])[:40]:
        en = i["display_name"].split("|")[0].strip()
        n = sum(c for p, c in pubs_in_catalog.items() if p and (p == en.lower() or en.lower() in p or p in en.lower()))
        top_orgs.append({"org": en, "records": i["count"], "catalog_entries": n})
    out["ogp_top_publishers"] = top_orgs

    # 3. Most downloaded federal datasets (last 12 months) vs. this catalogue
    rows = list(csv.DictReader(io.StringIO(S.get(TOP100_CSV, timeout=120).content.decode("utf-8-sig"))))
    months = sorted({(int(x["year_annee"]), int(x["month_mois"])) for x in rows})[-12:]
    agg, title = collections.Counter(), {}
    for x in rows:
        if (int(x["year_annee"]), int(x["month_mois"])) in months:
            try:
                agg[x["id"]] += int(x["downloads_telechargements"])
            except ValueError:
                pass
            title[x["id"]] = x["title"].strip()
    in_cat = {}
    for x in cat:
        ids = [x.get("source", {}).get("id", "")] + [u.rsplit("/", 1)[-1] for u in x.get("also_listed_at", [])]
        for i in ids:
            in_cat[i] = x["id"]
    excl = {x["id"]: x["reason"] for x in yaml.safe_load((ROOT / "data" / "curation" / "exclusions.yaml").read_text()) or []}
    top = [{"rank": n + 1, "id": k, "title": title[k], "downloads": v, "entry": in_cat.get(k),
            "excluded": None if in_cat.get(k) else excl.get(k)}
           for n, (k, v) in enumerate(agg.most_common(100))]
    out["ogp_top_downloads"] = {"months": [f"{y}-{m:02d}" for y, m in months], "datasets": top,
                                "covered_top50": sum(1 for t in top[:50] if t["entry"]),
                                "covered_top100": sum(1 for t in top if t["entry"]),
                                "excluded_top100": sum(1 for t in top if t["excluded"]),
                                "missing_top100": sum(1 for t in top if not t["entry"] and not t["excluded"])}

    # 4. GEO.ca (Canadian Geospatial Data Infrastructure): its 100 most popular records vs. this catalogue
    try:
        items = [x for s in (1, 51) for x in geocore_page(s)][:100]
        geo = [{"rank": n + 1, "id": x["id"], "title": x["title"].strip(), "popularity": int(x.get("popularity") or 0),
                "publisher": x.get("organisation", "").split(";")[0].strip(),
                "entry": in_cat.get(x["id"]), "excluded": None if in_cat.get(x["id"]) else excl.get(x["id"])}
               for n, x in enumerate(items)]
        out["geo_top_popular"] = {"datasets": geo, "covered": sum(1 for t in geo if t["entry"]),
                                  "excluded": sum(1 for t in geo if t["excluded"]),
                                  "missing": sum(1 for t in geo if not t["entry"] and not t["excluded"])}
        g = out["geo_top_popular"]
        print(f"geo.ca top-100 popular: covered {g['covered']}, excluded {g['excluded']}, missing {g['missing']}")
    except Exception as exc:  # noqa: BLE001
        out["errors"].append(f"geo.ca popularity: {exc}")
    write_json("coverage.json", out)
    d = out["ogp_top_downloads"]
    print(f"top-100 downloads: covered {d['covered_top100']}, excluded {d['excluded_top100']}, missing {d['missing_top100']}",
          "| errors:", out["errors"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
