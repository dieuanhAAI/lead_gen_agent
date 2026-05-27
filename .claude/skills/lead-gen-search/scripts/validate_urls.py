#!/usr/bin/env python3
"""
Validate URLs in leads_data.json before Excel export.

Checks three URL columns per row:
  - Website
  - Linkedin Company URL
  - Source url (for funding info)   ← required; broken rows are dropped

Exit codes:
  0  all source URLs valid (optional-field failures are non-fatal)
  1  one or more rows dropped due to broken source URL
  2  usage / file error
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL_COLUMNS = [
    "Website",
    "Linkedin Company URL",
    "Source url (for funding info)",
]
REQUIRED_URL_COLUMN = "Source url (for funding info)"

TIMEOUT = 10  # seconds per request
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36"
    )
}


def check_url(url: str) -> tuple[bool, str]:
    """Return (ok, reason). Treats 2xx/3xx as reachable."""
    if not url or not url.strip():
        return False, "empty"
    url = url.strip()
    if not url.startswith(("http://", "https://")):
        return False, "not an http/https URL"
    try:
        req = urllib.request.Request(url, headers=HEADERS, method="HEAD")
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return True, str(resp.status)
    except urllib.error.HTTPError as e:
        # Some servers reject HEAD; retry with GET
        if e.code in (405, 501):
            try:
                req = urllib.request.Request(url, headers=HEADERS)
                with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
                    return True, str(resp.status)
            except Exception as e2:
                return False, str(e2)
        return False, f"HTTP {e.code}"
    except urllib.error.URLError as e:
        return False, str(e.reason)
    except Exception as e:
        return False, str(e)


def validate(in_path: Path, out_path: Path) -> int:
    rows: list[dict] = json.loads(in_path.read_text(encoding="utf-8"))
    if not isinstance(rows, list):
        print("ERROR: JSON root must be an array", file=sys.stderr)
        return 2

    kept: list[dict] = []
    dropped: list[dict] = []
    warnings: list[str] = []
    total_checked = 0

    for i, row in enumerate(rows, start=1):
        name = row.get("Company name", f"row {i}")
        drop_row = False

        for col in URL_COLUMNS:
            url = row.get(col, "")
            if not url:
                continue  # blank fields skip validation
            total_checked += 1
            ok, reason = check_url(url)
            status_icon = "OK" if ok else "FAIL"
            print(f"  [{status_icon}] {name} | {col}: {url[:80]}  ({reason})")
            if not ok:
                if col == REQUIRED_URL_COLUMN:
                    drop_row = True
                    print(
                        f"       ^ REQUIRED — row will be dropped",
                        file=sys.stderr,
                    )
                else:
                    warnings.append(f"{name} | {col}: {reason}")
                    row[col] = ""  # clear broken optional URL

        if drop_row:
            row["_drop_reason"] = f"broken {REQUIRED_URL_COLUMN}"
            dropped.append(row)
        else:
            kept.append(row)

    # Write validated JSON (dropped rows excluded)
    out_path.write_text(json.dumps(kept, ensure_ascii=False, indent=2), encoding="utf-8")

    # Summary
    print(f"\nURL validation complete")
    print(f"  Checked : {total_checked} URLs across {len(rows)} companies")
    print(f"  Kept    : {len(kept)}")
    print(f"  Dropped : {len(dropped)}  (broken source URL)")
    if warnings:
        print(f"  Warnings: {len(warnings)} optional URLs cleared (row kept)")
        for w in warnings:
            print(f"    - {w}")
    if dropped:
        print("\nDropped companies:")
        for d in dropped:
            print(f"  - {d.get('Company name')} | {d.get(REQUIRED_URL_COLUMN)}")

    return 1 if dropped else 0


def main() -> None:
    if len(sys.argv) < 2:
        print(
            "Usage: python validate_urls.py <leads_data.json> [validated_leads.json]",
            file=sys.stderr,
        )
        sys.exit(2)

    in_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2]) if len(sys.argv) >= 3 else in_path  # overwrite by default

    if not in_path.exists():
        print(f"Input not found: {in_path}", file=sys.stderr)
        sys.exit(2)

    sys.exit(validate(in_path, out_path))


if __name__ == "__main__":
    main()
