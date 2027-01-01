"""
check_prices_api.py - tests the connection to the AGMARKNET data on data.gov.in.

Run from the project folder (CMD):
    py tools\\check_prices_api.py

It does NOT save anything. It only asks for a few coconut price records and prints a summary.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import price_data  # noqa: E402


def main():
    print("Checking the connection to data.gov.in ...\n")
    try:
        key = price_data.load_api_key(ROOT)
    except price_data.PriceFetchError as error:
        sys.exit("PROBLEM: " + str(error))
    if not key:
        sys.exit("PROBLEM: no API key found.\nCreate the file api_key.txt (see README_MARKET_PRICES.txt).")
    print(f"API key found ({len(key)} characters).")
    for commodity in price_data.COMMODITIES:
        try:
            records = price_data.fetch_commodity(commodity, key)
        except price_data.PriceFetchError as error:
            print(f"\n[{commodity}] PROBLEM: {error}")
            continue
        print(f"\n[{commodity}] {len(records)} valid price record(s) received.")
        if records:
            states = sorted({r["state"] for r in records})
            dates = sorted({r["arrival_date"] for r in records})
            print(f"  States: {len(states)}  (Karnataka included: {'Karnataka' in states})")
            print(f"  Price dates: {dates[0]} to {dates[-1]}  ({len(dates)} different day(s))")
            sample = records[0]
            print("  Example record:", sample["market"], "-", sample["district"], "-", sample["state"],
                  "| min", sample["min_price"], "max", sample["max_price"], "modal", sample["modal_price"],
                  "| date", sample["arrival_date"])
        else:
            print("  Nothing came back. The source may have no data for this name right now,")
            print("  or it uses another spelling (see COMMODITIES in price_data.py).")
    print("\nIf you saw records above, open the website and press 'Refresh prices now' on the Market Prices page.")


if __name__ == "__main__":
    main()
