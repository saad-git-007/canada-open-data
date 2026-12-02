"""Check every URL in the catalogue and record the result on each entry.

Checks entry url, docs_url, licence_url, also_listed_at and licence URLs.
Writes `verified` (date, status, code, final_url) on each entry and the full
report to data/generated/link-report.json.

Status meanings
  ok          2xx response (after redirects, if the final host is the same site)
  redirected  2xx, but the final address is on a different host (review the link)
  blocked     401/403/429, or 405 to a plain GET: the server refused this automated client;
              the page may be fine in a browser
  broken      404/410/5xx or DNS failure
  timeout     no response within the timeout (twice)
  error       TLS or other connection error

Independent fallback: Statistics Canada table pages (tv.action?pid=...) refuse automated
clients. When that happens the table is verified through Statistics Canada's own Web Data
Service (getCubeMetadata); a SUCCESS response records status "ok" with via="statcan-wds".

The script is honest about its client: it sends a descriptive User-Agent and does
not impersonate a browser. Sites that block automated clients are reported as such.

Usage: python scripts/check_links.py [--workers 12]
"""
from __future__ import annotations

import collections
import datetime as dt
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

import re

import requests

import yaml

from common import ROOT, catalog_files, load_file, load_vocab, save_file, session, write_json

MANUAL_MAX_AGE = 90  # days

TIMEOUT = 25
_host_locks: dict[str, threading.Lock] = collections.defaultdict(threading.Lock)
_local = threading.local()


def _session():
    if not hasattr(_local, "s"):
        _local.s = session()
    return _local.s


def _same_site(a: str, b: str) -> bool:
    ha, hb = urlparse(a).netloc.lower(), urlparse(b).netloc.lower()
    strip = lambda h: ".".join(h.split(".")[-2:])  # noqa: E731
    return ha == hb or strip(ha) == strip(hb)


BOT_WALLS = ("perfdrive.com", "captcha", "challenge")
WDS = "https://www150.statcan.gc.ca/t1/wds/rest/getCubeMetadata"


def statcan_wds(url: str) -> dict | None:
    m = re.search(r"pid=(\d{8})", url)
    if not m:
        return None
    try:
        r = _session().post(WDS, json=[{"productId": int(m.group(1))}], timeout=TIMEOUT)
        obj = r.json()[0]
        if obj.get("status") == "SUCCESS":
            return {"status": "ok", "code": 200, "final_url": url, "via": "statcan-wds",
                    "detail": f"{obj['object']['cubeTitleEn']} (data to {obj['object']['cubeEndDate']})"}
        return {"status": "broken", "code": None, "final_url": url, "via": "statcan-wds", "detail": str(obj)[:160]}
    except Exception as exc:  # noqa: BLE001
        return {"status": "error", "code": None, "final_url": url, "via": "statcan-wds", "detail": str(exc)[:160]}


def check(url: str) -> dict:
    res = _check(url)
    if res["status"] == "blocked" and "statcan.gc.ca" in url:
        return statcan_wds(url) or res
    return res


def _check(url: str) -> dict:
    host = urlparse(url).netloc
    for attempt in range(2):
        try:
            with _host_locks[host]:  # one request at a time per host
                s = _session()
                try:
                    r = s.head(url, allow_redirects=True, timeout=TIMEOUT)
                except requests.exceptions.TooManyRedirects:  # some servers loop on HEAD only
                    r = s.get(url, allow_redirects=True, timeout=TIMEOUT, stream=True)
                    r.close()
                if r.status_code in (400, 403, 404, 405, 406, 501) or r.status_code >= 500:
                    r = s.get(url, allow_redirects=True, timeout=TIMEOUT, stream=True)
                    r.close()
                time.sleep(0.3)
            code = r.status_code
            if any(w in r.url for w in BOT_WALLS):
                status = "blocked"
            elif 200 <= code < 300:
                status = "ok" if _same_site(url, r.url) else "redirected"
            elif code in (401, 403, 429, 405):  # 405 to a GET is a firewall refusing the client, not a missing page
                status = "blocked"
            else:
                status = "broken"
            return {"status": status, "code": code, "final_url": r.url}
        except requests.exceptions.Timeout:
            if attempt == 0:
                continue
            return {"status": "timeout", "code": None, "final_url": url}
        except requests.exceptions.ConnectionError as exc:
            msg = str(exc)
            if "Name or service not known" in msg or "NameResolutionError" in msg or "getaddrinfo" in msg:
                return {"status": "broken", "code": None, "final_url": url, "detail": "DNS lookup failed"}
            if attempt == 0:
                continue
            return {"status": "error", "code": None, "final_url": url, "detail": msg[:160]}
        except requests.exceptions.RequestException as exc:
            return {"status": "error", "code": None, "final_url": url, "detail": str(exc)[:160]}
    return {"status": "error", "code": None, "final_url": url}


def main(workers: int) -> int:
    today = dt.date.today().isoformat()
    files = {p: load_file(p) for p in catalog_files()}
    refs: dict[str, list[str]] = collections.defaultdict(list)  # url -> ["entry-id:field", ...]
    for entries in files.values():
        for e in entries:
            for field in ("url", "docs_url", "licence_url"):
                if e.get(field):
                    refs[e[field]].append(f"{e['id']}:{field}")
            for u in e.get("also_listed_at", []):
                refs[u].append(f"{e['id']}:also_listed_at")
    for lic in load_vocab("licences"):
        refs[lic["url"]].append(f"licence:{lic['id']}")

    urls = sorted(refs)
    print(f"checking {len(urls)} URLs with {workers} workers")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = dict(zip(urls, pool.map(check, urls)))

    # Manual confirmations (a person in a real browser) count only when automation could not confirm.
    manual_path = ROOT / "data" / "curation" / "manual-checks.yaml"
    manual = {m["url"]: m for m in (yaml.safe_load(manual_path.read_text()) or [])} if manual_path.exists() else {}
    for u, m in manual.items():
        age = (dt.date.today() - dt.date.fromisoformat(str(m["date"]))).days
        if u in results and results[u]["status"] != "ok" and m["result"] == "ok" and age <= MANUAL_MAX_AGE:
            results[u] = {**results[u], "http_status": results[u]["status"], "status": "ok", "via": "manual",
                          "detail": f"{m['method']} on {m['date']}: {m.get('note', '')}"}

    for entries in files.values():
        for e in entries:
            res = results[e["url"]]
            e["verified"] = {"date": today, "status": res["status"], "code": res["code"], "via": res.get("via", "http")}
            if res["final_url"].rstrip("/") != e["url"].rstrip("/") and res["status"] != "blocked":
                e["verified"]["final_url"] = res["final_url"]
    for path, entries in files.items():
        save_file(path, entries)

    report = [{"url": u, "used_by": refs[u], **results[u]} for u in urls]
    write_json("link-report.json", {"checked": today, "client": session().headers["User-Agent"], "results": report})
    counts = collections.Counter(r["status"] for r in report)
    print("summary:", dict(counts))
    for r in report:
        if r["status"] in ("broken", "error", "timeout"):
            print(f"  {r['status']:8} {r['code']}  {r['url']}  <- {', '.join(r['used_by'])}")
    return 0


if __name__ == "__main__":
    w = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 12
    sys.exit(main(w))
