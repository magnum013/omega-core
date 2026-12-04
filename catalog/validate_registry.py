#!/usr/bin/env python3
"""Automated integrity validator for Projeto Omega Hub registry and portal."""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY_PATH = os.path.join(ROOT, "catalog", "zenodo_registry.json")
PORTAL_PATH = os.path.join(ROOT, "docs", "index.html")
DOI_RE = re.compile(r"^10\.5281/zenodo\.\d{7,9}$")


def main() -> None:
    with open(REGISTRY_PATH, "r", encoding="utf-8") as fp:
        data = json.load(fp)

    records = data.get("records", [])
    assert len(records) == 16, f"Expected 16 Zenodo records, found {len(records)}"

    seen_indices = set()
    seen_dois = set()
    for rec in records:
        idx = rec["index"]
        doi = rec["doi"]
        assert idx not in seen_indices, f"Duplicate index: {idx}"
        assert doi not in seen_dois, f"Duplicate DOI: {doi}"
        assert DOI_RE.match(doi), f"Invalid DOI format: {doi}"
        assert rec["url"] == f"https://doi.org/{doi}", f"URL mismatch for {doi}"
        assert rec["title"] and rec["summary"], f"Empty title/summary for #{idx}"
        seen_indices.add(idx)
        seen_dois.add(doi)

    assert seen_indices == set(range(1, 17)), "Record indices must be 1..16"

    anchors = data.get("concept_anchors", [])
    assert len(anchors) == 4, f"Expected 4 concept/software anchors, found {len(anchors)}"
    for anc in anchors:
        assert DOI_RE.match(anc["doi"]), f"Invalid anchor DOI: {anc['doi']}"

    repos = data.get("repositories", [])
    assert len(repos) == 6, f"Expected 6 canonical repositories, found {len(repos)}"

    assert os.path.exists(PORTAL_PATH), "Missing docs/index.html"
    html = open(PORTAL_PATH, "r", encoding="utf-8").read()
    assert 'application/ld+json' in html, "Missing Schema.org JSON-LD in docs/index.html"
    assert 'og:title' in html, "Missing OpenGraph metadata in docs/index.html"
    for doi in seen_dois:
        assert doi in html, f"DOI {doi} not referenced in docs/index.html"

    print(f"[OK] Validated {len(records)} official DOIs, {len(anchors)} anchors, {len(repos)} repos, and docs/index.html.")


if __name__ == "__main__":
    main()
