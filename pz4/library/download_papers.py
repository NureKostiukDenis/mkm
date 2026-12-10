#!/usr/bin/env python3
"""
Download Open Access PDFs for all included (ТАК) papers from pz4/library/relevant_head.md
using OpenAlex API (and Unpaywall API for additional OA PDF locations).
Filename format: <tag>_<year>_<FirstAuthor>_<Venue>_<ShortTitle>.pdf
"""

import json
import os
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE_DIR = Path("/home/chrum/nure/mkm/pz4/library")
MD_PATH = BASE_DIR / "relevant_head.md"
REPORT_PATH = BASE_DIR / "download_report.json"

HEADERS = {
    "User-Agent": "Academic-SLR-Downloader/1.0 (mailto:chrum@nure.ua)",
    "Accept": "application/pdf,application/json;q=0.9,*/*;q=0.8",
}

STOPWORDS = {
    "a", "an", "the", "of", "for", "in", "on", "to", "with", "and", "or",
    "via", "by", "from", "using", "under", "toward", "towards", "into", "at",
}


def slugify(text: str, max_len: int = 40) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")
    if len(text) > max_len:
        text = text[:max_len].rstrip("-")
    return text or "Unknown"


def short_title_slug(title: str, max_words: int = 4, max_len: int = 42) -> str:
    clean = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    words = re.findall(r"[A-Za-z0-9]+", clean)
    picked = []
    for w in words:
        if len(picked) == 0 or w.lower() not in STOPWORDS:
            picked.append(w)
        if len(picked) >= max_words:
            break
    if not picked:
        picked = words[:max_words]
    return slugify("-".join(picked), max_len=max_len)


def first_author_surname(authors_str: str) -> str:
    first = authors_str.split(",")[0].strip()
    first = re.sub(r"\s+et\s+al\.?$", "", first, flags=re.I).strip()
    parts = first.split()
    surname = parts[-1] if parts else "Unknown"
    return slugify(surname, max_len=24)


def parse_included_papers():
    papers = []
    with open(MD_PATH, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            if line.startswith("## ") and i > 10:
                break
            if not re.match(r"^\|\s*[A-Z]\d+\s*\|", line):
                continue
            cols = [c.strip() for c in line.strip().split("|")[1:-1]]
            if len(cols) < 7:
                continue
            tag, title_col, authors_col, score_col, _, inc_col, link_col = cols[:7]
            if inc_col != "ТАК":
                continue

            # Extract *(Venue Year)* from title_col
            vm = re.search(r"\*\(([^)]+)\)\*\s*$", title_col)
            venue_year = vm.group(1).strip() if vm else ""
            clean_title = re.sub(r"\s*\*\([^)]+\)\*\s*$", "", title_col).strip()

            ym = re.search(r"(20\d{2})", venue_year)
            year = ym.group(1) if ym else "2024"
            venue = re.sub(r"\b20\d{2}\b", "", venue_year).strip(" ,;-") or "Paper"

            doi_m = re.search(r"10\.\d{4,9}/[^\s\)|\]>]+", link_col)
            doi = doi_m.group(0).rstrip(".,)") if doi_m else ""
            url_m = re.search(r"\((https?://[^)]+)\)", link_col)
            direct_url = url_m.group(1) if url_m else ""

            papers.append({
                "tag": tag,
                "title": clean_title,
                "authors": authors_col,
                "year": year,
                "venue": venue,
                "doi": doi,
                "direct_url": direct_url,
            })
    return papers


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": HEADERS["User-Agent"]})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def collect_pdf_candidates(paper: dict) -> list[str]:
    candidates = []
    seen = set()

    def add(u):
        if u and isinstance(u, str) and u.startswith("http") and u not in seen:
            seen.add(u)
            candidates.append(u)

    doi = paper["doi"]
    oa = None
    if doi:
        try:
            oa = fetch_json("https://api.openalex.org/works/https://doi.org/" + urllib.parse.quote(doi))
            time.sleep(0.5)
        except Exception:
            oa = None
    if not oa:
        try:
            res = fetch_json("https://api.openalex.org/works?search=" + urllib.parse.quote(paper["title"]) + "&per-page=1")
            time.sleep(0.5)
            if res.get("results"):
                cand = res["results"][0]
                if cand.get("title") and paper["title"].lower()[:25] in cand["title"].lower():
                    oa = cand
        except Exception:
            oa = None

    if oa:
        # Update year/author if missing
        if oa.get("publication_year"):
            paper["year"] = str(oa["publication_year"])
        # Prioritize repository PDFs (arXiv, PMC, Zenodo, institutional) alongside publisher PDFs
        repo_pdfs = []
        pub_pdfs = []
        for loc in oa.get("locations", []):
            pdf_u = loc.get("pdf_url")
            if not pdf_u:
                continue
            src_type = ((loc.get("source") or {}).get("type") or "").lower()
            if src_type == "repository" or any(h in pdf_u.lower() for h in ["arxiv.org", "zenodo.org", "hal.", "ncbi.nlm.nih.gov", "eprints", "handle.net", "ceur-ws.org", "joss.theoj.org"]):
                repo_pdfs.append(pdf_u)
            else:
                pub_pdfs.append(pdf_u)

        best_pdf = (oa.get("best_oa_location") or {}).get("pdf_url")
        oa_url = (oa.get("open_access") or {}).get("oa_url")

        # Put arXiv/repository PDFs first since publisher portals often block automated HTTP clients
        for u in repo_pdfs:
            add(u)
        add(best_pdf)
        for u in pub_pdfs:
            add(u)
        add(oa_url)

    # Also check Unpaywall for any additional PDF URLs
    if doi:
        try:
            upw = fetch_json("https://api.unpaywall.org/v2/" + urllib.parse.quote(doi) + "?email=chrum@nure.ua")
            time.sleep(0.5)
            for loc in upw.get("oa_locations", []):
                add(loc.get("url_for_pdf"))
            best = upw.get("best_oa_location") or {}
            add(best.get("url_for_pdf"))
            add(best.get("url"))
        except Exception:
            pass

    if paper["direct_url"] and paper["direct_url"].lower().endswith(".pdf"):
        add(paper["direct_url"])

    return candidates


def try_download_pdf(url: str, dest: Path) -> tuple[bool, str]:
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=35) as resp:
            data = resp.read()
            if len(data) < 8000:
                return False, f"too small ({len(data)} bytes)"
            if not data[:5] == b"%PDF-":
                ct = resp.headers.get("Content-Type", "")
                return False, f"not PDF (Content-Type={ct})"
            dest.write_bytes(data)
            return True, f"OK ({len(data) // 1024} KB)"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:
        return False, str(e)[:80]


def main():
    papers = parse_included_papers()
    print(f"Found {len(papers)} included (ТАК) papers in relevant_head.md")

    report = {"downloaded": [], "skipped": [], "failed": []}

    for idx, p in enumerate(papers, 1):
        tag = p["tag"]
        existing = list(BASE_DIR.glob(f"{tag}_*.pdf"))
        if existing and existing[0].stat().st_size > 8000 and existing[0].read_bytes()[:5] == b"%PDF-":
            print(f"[{idx:02d}/{len(papers)}] {tag}: SKIP (already exists: {existing[0].name})")
            report["skipped"].append({"tag": tag, "file": existing[0].name})
            continue

        candidates = collect_pdf_candidates(p)
        author_slug = first_author_surname(p["authors"])
        venue_slug = slugify(p["venue"], max_len=24)
        title_slug = short_title_slug(p["title"], max_words=4, max_len=40)
        filename = f"{tag}_{p['year']}_{author_slug}_{venue_slug}_{title_slug}.pdf"
        dest = BASE_DIR / filename

        success = False
        errors = []
        for u in candidates:
            ok, msg = try_download_pdf(u, dest)
            time.sleep(1.2)
            if ok:
                print(f"[{idx:02d}/{len(papers)}] {tag}: DOWNLOADED {filename} <- {u} ({msg})")
                report["downloaded"].append({"tag": tag, "file": filename, "url": u, "size": msg})
                success = True
                break
            else:
                errors.append(f"{u} -> {msg}")

        if not success:
            print(f"[{idx:02d}/{len(papers)}] {tag}: FAILED ({p['doi'] or p['direct_url']}) | {errors[:2]}")
            report["failed"].append({
                "tag": tag,
                "title": p["title"],
                "doi": p["doi"],
                "filename": filename,
                "candidates": candidates,
                "errors": errors,
            })

    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nDONE! Downloaded: {len(report['downloaded'])}, Skipped: {len(report['skipped'])}, Failed: {len(report['failed'])}")


if __name__ == "__main__":
    main()
