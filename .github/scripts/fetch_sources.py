"""Download openly licensed sources and request Wayback Machine snapshots.

Reads resources/sources/sources.json and writes:
  - resources/sources/files/<id>.<ext> for sources with "download": true
  - resources/sources/sources.lock.json with sha256, size, retrieval date and snapshot URL

Uses only the Python standard library. Safe to re-run: existing files are kept.
"""
import datetime
import hashlib
import json
import pathlib
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "resources/sources/sources.json"
LOCK = ROOT / "resources/sources/sources.lock.json"
FILES = ROOT / "resources/sources/files"
UA = {"User-Agent": "Mozilla/5.0 (ai-edu source archiver; +https://github.com/k0b41t/ai-edu)"}


def get(url, timeout=120):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), r.headers.get("Content-Type", "")


def snapshot(url):
    try:
        get("https://web.archive.org/save/" + url, timeout=90)
    except Exception as e:  # a failed save can still leave an older snapshot
        print("  save failed:", e)
    time.sleep(5)
    try:
        q = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="")
        data, _ = get(q, timeout=60)
        closest = json.loads(data).get("archived_snapshots", {}).get("closest") or {}
        return closest.get("url")
    except Exception as e:
        print("  lookup failed:", e)
        return None


def main():
    FILES.mkdir(parents=True, exist_ok=True)
    sources = json.loads(SRC.read_text())["sources"]
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    today = datetime.date.today().isoformat()
    for s in sources:
        sid = s["id"]
        entry = lock.get(sid, {})
        print(sid)
        if s.get("download"):
            path = FILES / f"{sid}.{s.get('ext', 'pdf')}"
            if not path.exists():
                errors = []
                # try any mirror links first, then the main url
                for u in s.get("downloadUrls", []) + [s["url"]]:
                    try:
                        data, ctype = get(u)
                        if s.get("ext", "pdf") == "pdf" and not data.startswith(b"%PDF"):
                            raise ValueError(f"not a PDF (Content-Type {ctype})")
                        path.write_bytes(data)
                        entry.update(retrieved=today, downloadedFrom=u)
                        break
                    except Exception as e:
                        print("  download failed:", u, e)
                        errors.append(f"{u}: {e}")
                else:
                    entry["downloadError"] = "; ".join(errors)
            if path.exists():
                data = path.read_bytes()
                entry.update(file=str(path.relative_to(ROOT)), sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))
                entry.pop("downloadError", None)
        if not entry.get("snapshot"):
            snap = snapshot(s["url"])
            if snap:
                entry.update(snapshot=snap, snapshotChecked=today)
        lock[sid] = entry
        LOCK.write_text(json.dumps(lock, indent=2) + "\n")  # save progress after each source
    LOCK.write_text(json.dumps(lock, indent=2) + "\n")
    write_readme(sources, lock)


def write_readme(sources, lock):
    """Human-readable source library, also published on the website."""
    gh = "https://github.com/k0b41t/ai-edu/blob/main/"
    rows = []
    for s in sources:
        e = lock.get(s["id"], {})
        copy = f"[saved copy]({gh}{e['file']})" if e.get("file") else ("download failed" if e.get("downloadError") else "link only")
        snap = f"[snapshot]({e['snapshot']})" if e.get("snapshot") else "pending"
        link = s.get("officialUrl", s["url"])
        rows.append(f"| {s['title']} | {s['publisher']}, {s['date']} | [link]({link}) | {copy} | {snap} | {s['license']} | {s['verified']} |")
    body = "\n".join(rows)
    (ROOT / "resources/sources/README.md").write_text(f"""---
title: Source Library
subtitle: Every source this guide relies on, with saved copies and permanent snapshots.
updated: {datetime.date.today().isoformat()}
---

This is the paper trail for the guide. Each source has its original link, a permanent [Wayback Machine](https://web.archive.org/) snapshot of the page as it stood when it was used, and the date it was last verified.

- **Saved copy:** openly licensed or public-domain documents are stored in this repository, under their own licenses (not the guide's MIT License).
- **Link only:** copyrighted documents (for example, College Board course frameworks) are not redistributed here; use the link or the snapshot.

The list is kept in `resources/sources/sources.json`. A GitHub workflow downloads the copies and records the snapshots whenever the list changes.

| Source | Publisher, date | Original | Copy | Snapshot | License | Last verified |
|---|---|---|---|---|---|---|
{body}
""")


if __name__ == "__main__":
    main()
