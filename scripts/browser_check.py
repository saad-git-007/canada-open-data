"""Second pass: re-check, in a real Chromium, every link the HTTP checker could not confirm.

Many government sites (Cloudflare, Radware, Akamai) refuse plain HTTP clients but serve
real browsers. This pass opens those URLs with nodriver, which drives Chrome over the
DevTools protocol without a WebDriver binary, then reads the rendered page:

  * page renders with real content      -> status ok, via "browser"
  * page title says 404 / not found      -> status broken, via "browser" (catches soft 404s)
  * a human-verification page remains    -> status stays "blocked", note "human verification"

It never solves CAPTCHAs or verification challenges. Those URLs keep "blocked" until a
person confirms them; record such confirmations in data/curation/manual-checks.yaml.

Runs headful (xvfb-run in CI). Usage: python scripts/browser_check.py [--all-blocked]
"""
from __future__ import annotations

import asyncio
import datetime as dt
import sys

from common import catalog_files, load_file, read_json, save_file, write_json

RETRY = {"blocked", "timeout", "error", "broken"}
CHALLENGE = ("just a moment", "attention required", "captcha", "performing security verification",
             "verify you are human", "access denied", "request rejected")
NOT_FOUND = ("404", "not found", "page could not be found", "introuvable")
WAIT_S = 25
URL_BUDGET_S = 60     # hard cap per URL: a page that never finishes loading must not stall the run
RUN_BUDGET_S = 35 * 60  # stop starting new URLs after this; the rest keep their HTTP status


async def classify(browser, url: str) -> dict:
    tab = await browser.get(url)
    title, text, final = "", "", url
    for _ in range(WAIT_S):
        await asyncio.sleep(1)
        try:
            title = (await tab.evaluate("document.title")) or ""
            text = (await tab.evaluate("document.body ? document.body.innerText.slice(0, 2000) : ''")) or ""
            final = (await tab.evaluate("location.href")) or url
        except Exception:  # noqa: BLE001 - page still navigating
            continue
        low = (title + " " + text[:400]).lower()
        if any(c in low for c in CHALLENGE) or "perfdrive.com" in final:
            continue  # challenge pages often clear themselves within a few seconds
        if len(text.strip()) > 200:
            break
    low_title = title.lower()
    low = (title + " " + text[:400]).lower()
    if any(c in low for c in CHALLENGE) or "perfdrive.com" in final:
        return {"status": "blocked", "via": "browser", "note": "human verification required", "title": title[:120]}
    if any(n in low_title for n in NOT_FOUND):
        return {"status": "broken", "via": "browser", "note": "page renders as not found", "title": title[:120], "final_url": final}
    if len(text.strip()) > 200:
        return {"status": "ok", "via": "browser", "title": title[:120], "final_url": final}
    return {"status": "error", "via": "browser", "note": "page rendered without content", "title": title[:120]}


async def run(urls: list[str]) -> dict[str, dict]:
    import nodriver as uc  # imported here so the rest of the pipeline does not need it

    import json
    import os
    import shutil
    import socket
    import subprocess
    import tempfile
    import urllib.request

    chrome = os.environ.get("CHROME_PATH") or next(
        (p for p in map(shutil.which, ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")) if p), None)
    if not chrome:
        raise RuntimeError("no Chrome/Chromium found; set CHROME_PATH")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    profile = tempfile.mkdtemp(prefix="cod-chrome-")
    # Launch Chrome ourselves and wait for its DevTools endpoint: nodriver's own launcher allows
    # only ~3 s, too short for a cold start on CI. --no-sandbox: Ubuntu 24.04 runners block
    # Chrome's user-namespace sandbox via AppArmor.
    proc = subprocess.Popen([chrome, f"--remote-debugging-port={port}", f"--user-data-dir={profile}", "--no-first-run",
                             "--no-default-browser-check", "--no-sandbox", "--lang=en-CA", "about:blank"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for _ in range(60):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=2) as r:
                print("chrome:", json.load(r).get("Browser"))
            break
        except OSError:
            if proc.poll() is not None:
                raise RuntimeError("Chrome exited: " + proc.stderr.read().decode(errors="replace")[-800:])
            await asyncio.sleep(0.5)
    else:
        proc.kill()
        raise RuntimeError("Chrome DevTools endpoint did not come up within 30 s")
    browser = await uc.start(host="127.0.0.1", port=port)
    out = {}
    loop = asyncio.get_running_loop()
    started = loop.time()
    try:
        for u in urls:
            if loop.time() - started > RUN_BUDGET_S:
                print("run budget reached; remaining URLs keep their HTTP status")
                break
            try:
                out[u] = await asyncio.wait_for(classify(browser, u), URL_BUDGET_S)
            except asyncio.TimeoutError:
                print(f"  skipped  {u}  (no result within {URL_BUDGET_S} s; keeps its HTTP status)")
                continue
            except Exception as exc:  # noqa: BLE001
                out[u] = {"status": "error", "via": "browser", "note": str(exc)[:160]}
            print(f"  {out[u]['status']:8} {u}  {out[u].get('title', '')}")
    finally:
        try:
            browser.stop()
        finally:
            proc.kill()
    return out


def main() -> int:
    report = read_json("link-report.json")
    if not report:
        print("run scripts/check_links.py first")
        return 1
    todo = [r["url"] for r in report["results"] if r["status"] in RETRY]
    print(f"browser pass over {len(todo)} URLs")
    if not todo:
        return 0
    results = asyncio.run(run(todo))
    today = dt.date.today().isoformat()
    for r in report["results"]:
        b = results.get(r["url"])
        if b:
            r["http_status"] = r["status"]
            r.update({k: v for k, v in b.items() if k != "final_url"})
            r["browser_checked"] = today
    write_json("link-report.json", report)
    for path in catalog_files():
        entries = load_file(path)
        for e in entries:
            b = results.get(e["url"])
            if b:
                e["verified"] = {"date": today, "status": b["status"], "code": e.get("verified", {}).get("code"), "via": "browser"}
                if b.get("note"):
                    e["verified"]["note"] = b["note"]
        save_file(path, entries)
    counts = {}
    for b in results.values():
        counts[b["status"]] = counts.get(b["status"], 0) + 1
    print("browser pass summary:", counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
