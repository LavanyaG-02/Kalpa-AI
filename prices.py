"""
prices.py - the Market Prices page (/prices) and its "Refresh now" button.

The page only shows prices that were really downloaded from AGMARKNET (see price_data.py).
"""

import os
import secrets
import sqlite3
import threading

from flask import flash, redirect, render_template, request, session, url_for
from markupsafe import Markup

import price_charts
import price_data
import shop_db

MAX_COMPARE = 6
_background_lock = threading.Lock()


def register_prices(app):
    price_data.init_price_tables(app)
    app.jinja_env.filters["inr"] = price_charts.inr
    app.jinja_env.filters["dmy"] = price_charts.dmy

    def db():
        return shop_db.get_db(app)

    def background_refresh():
        """Look for new prices without making the visitor wait."""
        if not _background_lock.acquire(blocking=False):
            return
        try:
            connection = sqlite3.connect(shop_db.database_path(app))
            connection.row_factory = sqlite3.Row
            try:
                price_data.refresh(app, connection, manual=False)
            finally:
                connection.close()
        except Exception:  # a failed background check must never crash the site
            pass
        finally:
            _background_lock.release()

    def pick(value, allowed):
        return value if value in allowed else ""

    @app.route("/prices")
    def prices():
        connection = db()
        info = price_data.status(connection)
        key_present = bool(_safe_key(app))
        if key_present and price_data.needs_auto_refresh(connection):
            threading.Thread(target=background_refresh, daemon=True).start()

        commodities = price_data.filter_options(connection)["commodities"]
        commodity = request.args.get("commodity", "")
        if commodity not in commodities:
            commodity = "Coconut" if "Coconut" in commodities else (commodities[0] if commodities else "")

        # Karnataka first: used as the starting filter when data for it exists
        states_all = price_data.filter_options(connection, commodity)["states"]
        if "state" in request.args:
            state = pick(request.args.get("state", ""), states_all)
        else:
            state = "Karnataka" if "Karnataka" in states_all else ""
        options = price_data.filter_options(connection, commodity, state)
        district = pick(request.args.get("district", ""), options["districts"])
        options = price_data.filter_options(connection, commodity, state, district)
        market = pick(request.args.get("market", ""), options["markets"])

        rows = price_data.latest_rows(connection, commodity, state, district, market)

        # comparison of chosen markets
        compare_ids = []
        for raw in request.args.getlist("compare")[:30]:
            if raw.isdigit() and int(raw) not in compare_ids:
                compare_ids.append(int(raw))
        compare_rows, compare_note = [], ""
        if compare_ids:
            compare_rows = price_data.rows_by_ids(connection, compare_ids[:MAX_COMPARE])
            if len(compare_ids) > MAX_COMPARE:
                compare_note = f"Only the first {MAX_COMPARE} selected markets are compared."
            if len(compare_rows) < 2:
                compare_note = "Select at least two rows to compare."
                compare_rows = []
        lowest = min((r["modal_price"] for r in compare_rows), default=None)
        compare_dates = {r["arrival_date"] for r in compare_rows}

        daily = price_data.daily_trend(connection, commodity, state, district, market)
        monthly = price_data.monthly_trend(connection, commodity, state, district, market)
        scope = ", ".join(x for x in (market, district, state) if x) or "all saved markets"

        return render_template(
            "prices.html",
            info=info, key_present=key_present, commodities=commodities, commodity=commodity,
            options=options, state=state, district=district, market=market, rows=rows,
            compare_ids=compare_ids, compare_rows=compare_rows, compare_note=compare_note,
            lowest=lowest, compare_mixed_dates=len(compare_dates) > 1,
            compare_chart=Markup(price_charts.compare_chart(compare_rows)),
            daily_chart=Markup(price_charts.line_chart(daily, label_format=price_charts.dmy)),
            monthly_chart=Markup(price_charts.line_chart(monthly)),
            daily_count=len(daily), monthly_count=len(monthly), scope=scope,
            source_name=price_data.SOURCE_NAME, source_url=price_data.SOURCE_URL,
            agmarknet_url=price_data.AGMARKNET_URL,
        )

    @app.route("/prices/refresh", methods=["POST"])
    def prices_refresh():
        sent = request.form.get("csrf", "")
        if not sent or not secrets.compare_digest(sent, session.get("csrf", "")):
            return ("Bad request", 400)
        ok, message = price_data.refresh(app, db(), manual=True)
        flash(message, "success" if ok else "error")
        keep = {k: request.form.get(k, "") for k in ("commodity", "state", "district", "market")}
        keep = {k: v for k, v in keep.items() if v or k == "state"}
        return redirect(url_for("prices", **keep))


def _safe_key(app):
    try:
        return price_data.load_api_key(app.root_path)
    except price_data.PriceFetchError:
        return ""
