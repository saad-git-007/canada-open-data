"""Shared helpers: load/save the catalogue, vocabularies and an HTTP session."""
from __future__ import annotations

import json
import pathlib
import re

import requests
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "data" / "catalog"
VOCAB_DIR = ROOT / "data" / "vocab"
GENERATED_DIR = ROOT / "data" / "generated"
SCHEMA_PATH = ROOT / "schema" / "entry.schema.json"

USER_AGENT = "canada-open-data-catalogue/1.0 (+https://github.com/saad-git-007/canada-open-data)"

REGIONS = {
    "CA": ("Canada-wide", "Ensemble du Canada"),
    "AB": ("Alberta", "Alberta"),
    "BC": ("British Columbia", "Colombie-Britannique"),
    "MB": ("Manitoba", "Manitoba"),
    "NB": ("New Brunswick", "Nouveau-Brunswick"),
    "NL": ("Newfoundland and Labrador", "Terre-Neuve-et-Labrador"),
    "NS": ("Nova Scotia", "Nouvelle-Écosse"),
    "NT": ("Northwest Territories", "Territoires du Nord-Ouest"),
    "NU": ("Nunavut", "Nunavut"),
    "ON": ("Ontario", "Ontario"),
    "PE": ("Prince Edward Island", "Île-du-Prince-Édouard"),
    "QC": ("Quebec", "Québec"),
    "SK": ("Saskatchewan", "Saskatchewan"),
    "YT": ("Yukon", "Yukon"),
}

TYPE_LABELS = {"portal": "Portal", "dataset": "Dataset", "api": "API", "bulk": "Bulk download"}


class _Dumper(yaml.SafeDumper):
    """Indent lists under their keys and never wrap long lines."""

    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)


def session() -> requests.Session:
    s = requests.Session()
    s.headers["User-Agent"] = USER_AGENT
    return s


def load_vocab(name: str):
    return yaml.safe_load((VOCAB_DIR / f"{name}.yaml").read_text(encoding="utf-8"))


def catalog_files():
    return sorted(CATALOG_DIR.glob("*.yaml"))


def load_file(path: pathlib.Path) -> list[dict]:
    return yaml.safe_load(path.read_text(encoding="utf-8")) or []


KEY_ORDER = ["id", "name", "name_fr", "description", "url", "docs_url", "type", "publisher", "jurisdiction",
             "subjects", "keywords", "licence", "licence_url", "openness_note", "formats", "frequency", "auth",
             "also_listed_at", "harvest", "source", "metadata_modified", "verified"]


def _ordered(e: dict) -> dict:
    out = {k: e[k] for k in KEY_ORDER if k in e}
    out.update({k: v for k, v in e.items() if k not in out and not k.startswith("_")})
    return out


def save_file(path: pathlib.Path, entries: list[dict]) -> None:
    entries = [_ordered(e) for e in entries]
    header = f"# {path.stem} — curated entries. Machine-filled fields are written by scripts/enrich.py and scripts/check_links.py.\n"
    body = yaml.dump(entries, Dumper=_Dumper, allow_unicode=True, sort_keys=False, width=10_000)
    path.write_text(header + body, encoding="utf-8")


def load_catalog() -> list[dict]:
    out = []
    for f in catalog_files():
        for e in load_file(f):
            e["_file"] = f.name
            out.append(e)
    return out


def norm_url(u: str) -> str:
    """Normalise a URL for duplicate detection."""
    u = u.strip().lower()
    u = re.sub(r"^https?://(www\d?\.)?", "", u)
    u = re.sub(r"#.*$", "", u)
    u = re.sub(r"[?&](lang|utm_[a-z]+)=[^&]*", "", u)
    u = re.sub(r"/(en|fr|eng|fra)(/|$)", "/", u)
    return u.rstrip("/")


def write_json(name: str, data) -> None:
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    (GENERATED_DIR / name).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def read_json(name: str, default=None):
    p = GENERATED_DIR / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default
