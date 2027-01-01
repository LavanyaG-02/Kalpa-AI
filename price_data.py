"""
price_data.py - real coconut market prices for the Market Prices page.

WHERE THE DATA COMES FROM
-------------------------
AGMARKNET (Ministry of Agriculture and Farmers Welfare, Government of India), published as
open data on data.gov.in:
    "Current Daily Price of Various Commodities from Various Markets (Mandi)"
You need a FREE data.gov.in API key (see README_MARKET_PRICES.txt).

HOW IT WORKS
------------
1. We ask the API for the commodities listed in COMMODITIES.
2. Every price record is checked and saved in the SQLite database (table market_prices).
3. The page shows what is saved, together with the date of each price and the time we last
   asked the API. If the API cannot be reached, the LAST SAVED prices stay on screen and the
   page says clearly that they are not live.

NOTHING HERE CREATES, GUESSES OR SAMPLES PRICES. A price exists only if the API returned it.
"""

import json
import math
import os
import re
import sqlite3
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta

import shop_db  # we reuse the same database file as the shop

API_BASE = os.environ.get(
    "PRICE_API_BASE",
    "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070",
)
SOURCE_NAME = "AGMARKNET (Ministry of Agriculture and Farmers Welfare, Government of India) via data.gov.in"
SOURCE_URL = "https://data.gov.in/resource/current-daily-price-various-commodities-various-markets-mandi"
AGMARKNET_URL = "https://agmarknet.gov.in"

# Names exactly as used in the AGMARKNET data. A name with no data is simply ignored.
COMMODITIES = ["Coconut", "Copra"]

PAGE_SIZE = 500
MAX_PAGES = 6
TIMEOUT_SECONDS = 15
MANUAL_COOLDOWN_SECONDS = 300      # "Refresh now" can be used once every 5 minutes
AUTO_RETRY_SECONDS = 1800          # automatic attempt at most every 30 minutes
AUTO_REFRESH_AFTER_HOURS = 6       # automatic refresh when saved prices are older than this
LIVE_WITHIN_HOURS = 24             # "live" label only if the last successful fetch is this recent

SCHEMA = """
CREATE TABLE IF NOT EXISTS market_prices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT NOT NULL,
    district TEXT NOT NULL,
    market TEXT NOT NULL,
    commodity TEXT NOT NULL,
    variety TEXT NOT NULL DEFAULT '',
    grade TEXT NOT NULL DEFAULT '',
    arrival_date TEXT NOT NULL,          -- YYYY-MM-DD, the date the market reported the price
    min_price REAL NOT NULL,             -- Rs per quintal
    max_price REAL NOT NULL,
    modal_price REAL NOT NULL,
    fetched_at TEXT NOT NULL,            -- when WE saved it
    UNIQUE (state, district, market, commodity, variety, grade, arrival_date)
);
CREATE INDEX IF NOT EXISTS idx_prices_lookup ON market_prices (commodity, state, district, market, arrival_date);
CREATE TABLE IF NOT EXISTS price_fetch_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    attempted_at TEXT NOT NULL,
    ok INTEGER NOT NULL,
    records_saved INTEGER NOT NULL DEFAULT 0,
    message TEXT NOT NULL
);
"""


class PriceFetchError(Exception):
    """A readable reason why prices could not be fetched."""


# ---------------------------------------------------------------- setup
def init_price_tables(app):
    connection = sqlite3.connect(shop_db.database_path(app))
    connection.executescript(SCHEMA)
    connection.commit()
    connection.close()


def now_text():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def load_api_key(root_path):
    """The key comes from the DATA_GOV_API_KEY setting or from the file api_key.txt."""
    key = os.environ.get("DATA_GOV_API_KEY", "").strip()
    if not key:
        path = os.path.join(root_path, "api_key.txt")
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as handle:
                for line in handle:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        key = line
                        break
    if key and not re.fullmatch(r"[A-Za-z0-9_\-\.]{10,200}", key):
        raise PriceFetchError("The API key in api_key.txt looks wrong. It should be one line of letters and numbers.")
    return key


# ---------------------------------------------------------------- fetching
def _clean_text(value, limit=80):
    return re.sub(r"\s+", " ", str(value or "")).strip()[:limit]


def _parse_date(text):
    text = _clean_text(text, 20)
    for pattern in ("%d/%m/%Y", "%Y-%m-%d", "%d-%m-%Y"):
        try:
            parsed = datetime.strptime(text, pattern).date()
        except ValueError:
            continue
        if date(2000, 1, 1) <= parsed <= date.today() + timedelta(days=1):
            return parsed.isoformat()
    return None


def _parse_price(value):
    try:
        number = float(str(value).replace(",", "").strip())
    except ValueError:
        return None
    return number if math.isfinite(number) and number > 0 else None


def normalise_record(record):
    """Return a clean dict, or None if the record is incomplete or looks wrong."""
    if not isinstance(record, dict):
        return None
    clean = {
        "state": _clean_text(record.get("state")),
        "district": _clean_text(record.get("district")),
        "market": _clean_text(record.get("market")),
        "commodity": _clean_text(record.get("commodity")),
        "variety": _clean_text(record.get("variety")),
        "grade": _clean_text(record.get("grade")),
        "arrival_date": _parse_date(record.get("arrival_date")),
        "min_price": _parse_price(record.get("min_price")),
        "max_price": _parse_price(record.get("max_price")),
        "modal_price": _parse_price(record.get("modal_price")),
    }
    required = ("state", "district", "market", "commodity", "arrival_date", "min_price", "max_price", "modal_price")
    if any(not clean[name] for name in required):
        return None
    if clean["min_price"] > clean["max_price"]:
        return None
    return clean


def _request_json(url, key):
    request = urllib.request.Request(url, headers={"User-Agent": "Kalpavriksha-college-project/1.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            body = response.read(8_000_000)
    except urllib.error.HTTPError as error:
        reason = {401: "the API key was rejected", 403: "access was refused (check the API key)",
                  429: "too many requests, try again later"}.get(error.code, f"server answered HTTP {error.code}")
        raise PriceFetchError(f"data.gov.in: {reason}.") from None
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        raise PriceFetchError("Could not reach data.gov.in (no internet or the site is down).") from None
    try:
        return json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise PriceFetchError("data.gov.in sent an answer that could not be read.") from None


def fetch_commodity(commodity, key):
    """Download all price records of one commodity. Returns a list of clean records."""
    records, offset, total = [], 0, None
    for _ in range(MAX_PAGES):
        query = urllib.parse.urlencode({
            "api-key": key, "format": "json", "limit": PAGE_SIZE, "offset": offset,
            "filters[commodity]": commodity,
        })
        data = _request_json(f"{API_BASE}?{query}", key)
        if not isinstance(data, dict):
            raise PriceFetchError("data.gov.in sent an unexpected answer.")
        if data.get("error"):
            raise PriceFetchError("data.gov.in reported an error: " + _clean_text(data["error"], 120).replace(key, "***"))
        rows = data.get("records")
        if not isinstance(rows, list):
            raise PriceFetchError("data.gov.in answer has no price records.")
        records.extend(rows)
        try:
            total = int(data.get("total", len(records)))
        except (TypeError, ValueError):
            total = len(records)
        offset += PAGE_SIZE
        if not rows or len(records) >= total:
            break
    good = [r for r in (normalise_record(x) for x in records) if r]
    # keep only the commodity we asked for (the filter should already do this)
    return [r for r in good if r["commodity"].lower() == commodity.lower()]


# ---------------------------------------------------------------- saving
def save_records(connection, records):
    stamp = now_text()
    connection.executemany(
        "INSERT INTO market_prices (state, district, market, commodity, variety, grade, arrival_date, "
        "min_price, max_price, modal_price, fetched_at) "
        "VALUES (:state, :district, :market, :commodity, :variety, :grade, :arrival_date, "
        ":min_price, :max_price, :modal_price, :fetched_at) "
        "ON CONFLICT (state, district, market, commodity, variety, grade, arrival_date) DO UPDATE SET "
        "min_price = excluded.min_price, max_price = excluded.max_price, "
        "modal_price = excluded.modal_price, fetched_at = excluded.fetched_at",
        [dict(r, fetched_at=stamp) for r in records],
    )
    connection.commit()


def _log(connection, ok, saved, message):
    connection.execute("INSERT INTO price_fetch_log (attempted_at, ok, records_saved, message) VALUES (?, ?, ?, ?)",
                       (now_text(), 1 if ok else 0, saved, message[:300]))
    connection.commit()


def _seconds_since(text):
    if not text:
        return None
    return (datetime.now() - datetime.strptime(text, "%Y-%m-%d %H:%M:%S")).total_seconds()


def refresh(app, connection, manual=False):
    """
    Try to download fresh prices. Returns (ok, message).
    Never raises, and never deletes saved prices.
    """
    last = connection.execute("SELECT attempted_at FROM price_fetch_log ORDER BY id DESC LIMIT 1").fetchone()
    waited = _seconds_since(last["attempted_at"]) if last else None
    limit = MANUAL_COOLDOWN_SECONDS if manual else AUTO_RETRY_SECONDS
    if waited is not None and waited < limit:
        wait_more = int((limit - waited) // 60) + 1
        return False, f"Please wait about {wait_more} minute(s) before asking for new prices again."

    try:
        key = load_api_key(app.root_path)
        if not key:
            message = "No data.gov.in API key found, so live prices cannot be downloaded yet."
            _log(connection, False, 0, message)
            return False, message
        saved, found_any = 0, False
        for commodity in COMMODITIES:
            records = fetch_commodity(commodity, key)
            if records:
                found_any = True
                save_records(connection, records)
                saved += len(records)
        if not found_any:
            message = "data.gov.in answered, but it had no coconut price records right now."
            _log(connection, False, 0, message)
            return False, message
        message = f"Downloaded {saved} price record(s) from data.gov.in."
        _log(connection, True, saved, message)
        return True, message
    except PriceFetchError as error:
        message = str(error)
    except sqlite3.Error:
        message = "The prices could not be saved in the database."
    _log(connection, False, 0, message)
    return False, message


def needs_auto_refresh(connection):
    row = connection.execute("SELECT attempted_at FROM price_fetch_log WHERE ok = 1 ORDER BY id DESC LIMIT 1").fetchone()
    age = _seconds_since(row["attempted_at"]) if row else None
    return age is None or age > AUTO_REFRESH_AFTER_HOURS * 3600


# ---------------------------------------------------------------- reading
def status(connection):
    """What the page shows in the 'data source and update' box."""
    last_ok = connection.execute("SELECT attempted_at, records_saved FROM price_fetch_log WHERE ok = 1 ORDER BY id DESC LIMIT 1").fetchone()
    last_try = connection.execute("SELECT attempted_at, ok, message FROM price_fetch_log ORDER BY id DESC LIMIT 1").fetchone()
    newest = connection.execute("SELECT MAX(arrival_date) AS d FROM market_prices").fetchone()["d"]
    total = connection.execute("SELECT COUNT(*) AS n FROM market_prices").fetchone()["n"]
    age = _seconds_since(last_ok["attempted_at"]) if last_ok else None
    return {
        "has_data": total > 0,
        "total_records": total,
        "newest_price_date": newest,
        "last_success": last_ok["attempted_at"] if last_ok else None,
        "last_attempt": last_try["attempted_at"] if last_try else None,
        "last_attempt_ok": bool(last_try["ok"]) if last_try else None,
        "last_message": last_try["message"] if last_try else "",
        "is_live": age is not None and age <= LIVE_WITHIN_HOURS * 3600,
    }


def _where(commodity, state, district, market):
    clauses, params = [], []
    for column, value in (("commodity", commodity), ("state", state), ("district", district), ("market", market)):
        if value:
            clauses.append(f"p.{column} = ?")
            params.append(value)
    return (" AND " + " AND ".join(clauses)) if clauses else "", params


def latest_rows(connection, commodity="", state="", district="", market=""):
    """The newest saved price of every market / variety / grade. Karnataka is listed first."""
    where, params = _where(commodity, state, district, market)
    sql = (
        "SELECT p.* FROM market_prices p JOIN ("
        "  SELECT state, district, market, commodity, variety, grade, MAX(arrival_date) AS d "
        "  FROM market_prices GROUP BY state, district, market, commodity, variety, grade"
        ") m ON p.state = m.state AND p.district = m.district AND p.market = m.market "
        "AND p.commodity = m.commodity AND p.variety = m.variety AND p.grade = m.grade AND p.arrival_date = m.d "
        "WHERE 1 = 1" + where +
        " ORDER BY CASE WHEN p.state = 'Karnataka' THEN 0 ELSE 1 END, p.state, p.district, p.market, p.variety, p.grade"
    )
    return connection.execute(sql, params).fetchall()


def rows_by_ids(connection, ids):
    if not ids:
        return []
    marks = ",".join("?" * len(ids))
    return connection.execute(f"SELECT * FROM market_prices WHERE id IN ({marks})", ids).fetchall()


def filter_options(connection, commodity="", state="", district=""):
    def values(column, extra_where="", params=()):
        sql = f"SELECT DISTINCT {column} AS v FROM market_prices WHERE 1 = 1"
        args = []
        if commodity:
            sql += " AND commodity = ?"
            args.append(commodity)
        sql += extra_where
        args += list(params)
        return [r["v"] for r in connection.execute(sql + f" ORDER BY {column}", args)]

    states = values("state")
    states.sort(key=lambda s: (s != "Karnataka", s))
    districts = values("district", " AND state = ?", (state,)) if state else []
    markets = []
    if state and district:
        markets = values("market", " AND state = ? AND district = ?", (state, district))
    elif state:
        markets = values("market", " AND state = ?", (state,))
    commodities = [r["commodity"] for r in connection.execute("SELECT DISTINCT commodity FROM market_prices ORDER BY commodity")]
    return {"states": states, "districts": districts, "markets": markets, "commodities": commodities}


def daily_trend(connection, commodity="", state="", district="", market="", days=30):
    """Average modal price per day for the last `days` days that have saved prices."""
    where, params = _where(commodity, state, district, market)
    rows = connection.execute(
        "SELECT p.arrival_date AS label, ROUND(AVG(p.modal_price), 0) AS value, COUNT(*) AS n "
        "FROM market_prices p WHERE 1 = 1" + where + " GROUP BY p.arrival_date ORDER BY p.arrival_date DESC LIMIT ?",
        params + [days]).fetchall()
    return [dict(r) for r in reversed(rows)]


def monthly_trend(connection, commodity="", state="", district="", market="", months=12):
    where, params = _where(commodity, state, district, market)
    rows = connection.execute(
        "SELECT substr(p.arrival_date, 1, 7) AS label, ROUND(AVG(p.modal_price), 0) AS value, COUNT(*) AS n "
        "FROM market_prices p WHERE 1 = 1" + where + " GROUP BY substr(p.arrival_date, 1, 7) ORDER BY label DESC LIMIT ?",
        params + [months]).fetchall()
    return [dict(r) for r in reversed(rows)]
