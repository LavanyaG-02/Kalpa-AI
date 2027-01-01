"""
find_karnataka.py - finds out why Karnataka coconut prices are (not) showing.

Run from the project folder (CMD):
    py tools\\find_karnataka.py

It saves nothing. It asks data.gov.in three questions and prints the answers:
  1. Which states have Coconut / Copra prices today?
  2. What does Karnataka report at all? (any commodity with "coco" or "copra" in the name)
  3. Which Karnataka markets report, and on which dates?
Copy the whole output and send it back if Karnataka is still missing.
"""

import os
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import price_data  # noqa: E402


def ask(key, filters, pages=6):
    """Return raw rows for the given filters (no cleaning, so nothing is hidden)."""
    rows, offset = [], 0
    for _ in range(pages):
        params = {"api-key": key, "format": "json", "limit": 500, "offset": offset}
        params.update(filters)
        data = price_data._request_json(f"{price_data.API_BASE}?{urllib.parse.urlencode(params)}", key)
        if not isinstance(data, dict) or data.get("error"):
            raise price_data.PriceFetchError("unexpected answer: " + str(data.get("error") if isinstance(data, dict) else data)[:120])
        part = data.get("records") or []
        rows.extend(part)
        try:
            total = int(data.get("total", len(rows)))
        except (TypeError, ValueError):
            total = len(rows)
        offset += 500
        if not part or len(rows) >= total:
            break
    return rows


def main():
    key = price_data.load_api_key(ROOT)
    if not key:
        sys.exit("PROBLEM: no API key found (see README_MARKET_PRICES.txt).")
    print("Asking data.gov.in about Karnataka ...\n")

    print("1) States that report Coconut / Copra:")
    for name in ("Coconut", "Copra"):
        try:
            rows = ask(key, {"filters[commodity]": name})
        except price_data.PriceFetchError as error:
            print(f"   {name}: PROBLEM {error}")
            continue
        states = sorted({str(r.get("state", "?")) for r in rows})
        print(f"   {name}: {len(rows)} rows; states = {', '.join(states) if states else 'none'}")

    print("\n2) Everything Karnataka reports (commodity names containing coco / copra / nut):")
    try:
        rows = ask(key, {"filters[state]": "Karnataka"}, pages=8)
    except price_data.PriceFetchError as error:
        print("   PROBLEM:", error)
        return
    print(f"   Karnataka rows in total (all commodities): {len(rows)}")
    if not rows:
        print("   Karnataka sent nothing at all today. Either no Karnataka market has reported yet")
        print("   or the state filter spelling differs. Try again later in the day (after about 6 pm).")
        return
    names = sorted({str(r.get("commodity", "?")) for r in rows})
    hits = [n for n in names if any(w in n.lower() for w in ("coco", "copra", "nut"))]
    print("   Matching commodity names:", ", ".join(hits) if hits else "none")
    print(f"   (Karnataka reports {len(names)} commodities in all.)")

    print("\n3) Karnataka coconut / copra markets and dates:")
    shown = 0
    for r in rows:
        if any(w in str(r.get("commodity", "")).lower() for w in ("coco", "copra")):
            print("  ", r.get("market"), "-", r.get("district"), "|", r.get("commodity"), "|",
                  r.get("variety"), "|", "min", r.get("min_price"), "max", r.get("max_price"),
                  "modal", r.get("modal_price"), "|", r.get("arrival_date"))
            shown += 1
            if shown >= 25:
                print("   ... (first 25 shown)")
                break
    if not shown:
        print("   No coconut or copra rows from Karnataka in this download.")
    dates = sorted({str(r.get("arrival_date")) for r in rows})
    print("\n   Dates Karnataka reported on:", ", ".join(dates[:5]), "..." if len(dates) > 5 else "")


if __name__ == "__main__":
    main()
