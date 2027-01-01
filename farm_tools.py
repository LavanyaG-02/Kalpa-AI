"""
farm_tools.py - the FARM TOOLS pages (/tools): four calculators for coconut farmers.

  1. Planting Calculator      (/tools/planting)    palms, rows, pits, seedlings, pit materials
  2. Fertiliser Planner       (/tools/fertiliser)  doses per palm and for the whole garden
  3. Irrigation Water Planner (/tools/water)       litres per palm / per day / per month
  4. Income Estimator         (/tools/income)      income, cost, profit, break-even price

EVERY NUMBER COMES FROM THE WEBSITE'S OWN CULTIVATION GUIDE (which cites TNAU and ICAR-CPCRI).
The tables below are copied from those chapters; nothing is invented. Each table says which
chapter it comes from. The calculators only do the arithmetic (multiply, divide, convert).

HOW EACH PAGE WORKS
  The form is sent with GET (the numbers appear in the address), Flask reads them,
  checks them (parse_number), calls one of the plain functions below, and the template
  shows the result. The functions have no Flask code in them, so they are easy to test.
"""

import datetime
import math

from flask import render_template, request

# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


class ToolError(ValueError):
    """A mistake in what the user typed. The message is shown on the page."""


def parse_number(source, key, label, low, high, required=True, default=None):
    """Read one number from the form, check it, and return it as a float."""
    raw = (source.get(key) or "").strip().replace(",", "")
    if raw == "":
        if required:
            raise ToolError(f"Please enter {label}.")
        return default
    try:
        value = float(raw)
    except ValueError:
        raise ToolError(f"{label} must be a number (for example 250 or 7.5).")
    if not math.isfinite(value) or value < low or value > high:
        raise ToolError(f"{label} must be between {low:g} and {high:g}.")
    return value


def indian(value, decimals=0):
    """Format a number in the Indian way: 1,25,000 and 12,345.6"""
    value = round(float(value), decimals)
    negative = value < 0
    text = f"{abs(value):.{decimals}f}"
    whole, _, fraction = text.partition(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        groups = []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        if head:
            groups.insert(0, head)
        whole = ",".join(groups + [tail])
    return ("-" if negative else "") + whole + (("." + fraction) if fraction else "")


def pick(source, key, allowed, label):
    """Read a drop-down choice and make sure it is one of the allowed values."""
    value = (source.get(key) or "").strip()
    if value not in allowed:
        raise ToolError(f"Please choose a valid {label}.")
    return value


# ---------------------------------------------------------------------------
# 1. PLANTING CALCULATOR
# Source: Cultivation Guide, chapter 02 (Land Preparation) and chapter 04 (Planting Method) - TNAU.
#   spacing 7.5 m x 7.5 m (25 ft x 25 ft), about 175 palms per hectare, about 70 per acre
#   pit 3 ft x 3 ft x 3 ft, filled to 2 ft with EQUAL parts farmyard manure, red earth and sand
# ---------------------------------------------------------------------------

ACRE_M2 = 4046.8564224
AREA_UNITS = {
    "acre": ("Acre", ACRE_M2),
    "hectare": ("Hectare", 10000.0),
    "guntha": ("Guntha (40 guntas = 1 acre)", ACRE_M2 / 40),
    "sqm": ("Square metre", 1.0),
}
FOOT = 0.3048
PIT_SIDE_M = 3 * FOOT                       # 3 ft
PIT_VOLUME_M3 = PIT_SIDE_M ** 3             # dug out of the ground
PIT_FILL_M3 = PIT_SIDE_M * PIT_SIDE_M * (2 * FOOT)   # filled to 2 ft
PIT_PART_M3 = PIT_FILL_M3 / 3               # equal parts FYM : red earth : sand
TNAU_SPACING_M = 7.5
TNAU_PALMS_PER_HECTARE = 175


def _floor(value):
    return int(math.floor(value + 1e-9))


def pit_materials(palms):
    """Soil to dig and filling materials for the planting pits (all palms)."""
    return {
        "pits": palms,
        "dug_m3": palms * PIT_VOLUME_M3,
        "mix_m3": palms * PIT_FILL_M3,
        "each_part_m3": palms * PIT_PART_M3,
        "per_pit_dug_m3": PIT_VOLUME_M3,
        "per_pit_part_m3": PIT_PART_M3,
    }


def seedlings_needed(palms, extra_percent):
    return int(math.ceil(palms * (1 + extra_percent / 100.0) - 1e-9))


def planting_by_area(area, unit, spacing, extra_percent=0.0):
    """Quick estimate: land area divided by the area one palm needs."""
    area_m2 = area * AREA_UNITS[unit][1]
    per_palm_m2 = spacing * spacing
    palms = _floor(area_m2 / per_palm_m2)
    result = {
        "mode": "area",
        "area_m2": area_m2,
        "area_acre": area_m2 / ACRE_M2,
        "area_hectare": area_m2 / 10000.0,
        "spacing": spacing,
        "per_palm_m2": per_palm_m2,
        "palms": palms,
        "per_hectare": _floor(10000.0 / per_palm_m2),
        "per_acre": _floor(ACRE_M2 / per_palm_m2),
        "seedlings": seedlings_needed(palms, extra_percent),
        "extra_percent": extra_percent,
        "materials": pit_materials(palms),
        "is_tnau_spacing": abs(spacing - TNAU_SPACING_M) < 1e-9,
    }
    return result


def planting_by_plot(length, width, spacing, margin, extra_percent=0.0):
    """Exact layout of a rectangular plot: rows x columns, keeping a margin at the boundary."""
    usable_length = length - 2 * margin
    usable_width = width - 2 * margin
    if usable_length < 0 or usable_width < 0:
        raise ToolError("The boundary margin is too large for this plot. Reduce the margin.")
    columns = _floor(usable_length / spacing) + 1
    rows = _floor(usable_width / spacing) + 1
    palms = rows * columns
    area_m2 = length * width
    return {
        "mode": "plot",
        "length": length, "width": width, "margin": margin, "spacing": spacing,
        "rows": rows, "columns": columns, "palms": palms,
        "area_m2": area_m2,
        "area_acre": area_m2 / ACRE_M2,
        "area_hectare": area_m2 / 10000.0,
        "per_hectare": palms / (area_m2 / 10000.0),
        "seedlings": seedlings_needed(palms, extra_percent),
        "extra_percent": extra_percent,
        "materials": pit_materials(palms),
        "is_tnau_spacing": abs(spacing - TNAU_SPACING_M) < 1e-9,
    }


# ---------------------------------------------------------------------------
# 2. FERTILISER PLANNER
# Source: Cultivation Guide, chapter 06 (Fertilizer Management).
#   TNAU Tamil Nadu schedule (straight fertilisers, grams per palm per year)
#   Karnataka (TNAU nutrient page): 4th year, pre- and post-monsoon doses (g of N, P2O5, K2O)
#   Kerala guidance (TNAU nutrient page): grams of N, P2O5, K2O per palm per year
#   Typical grades used in the chapter's worked example: urea 46% N, super phosphate 16% P2O5,
#   muriate of potash 60% K2O. The bag may differ, so the grades can be changed on the page.
# ---------------------------------------------------------------------------

DEFAULT_GRADES = {"urea": 46.0, "ssp": 16.0, "mop": 60.0}

# (label, compost kg, urea g, super phosphate g, muriate of potash g)
TNAU_SCHEDULE = {
    "m6": ("6th month after planting", 10, 0, 0, 0),
    "y2": ("2nd year", 20, 300, 500, 500),
    "y3": ("3rd year", 30, 600, 1000, 1000),
    "y4": ("4th year", 40, 900, 1500, 1500),
    "y5": ("5th year onwards", 50, 1200, 2000, 2000),
}

# Karnataka, 4th year (TNAU): g per palm of (N, P2O5, K2O); organic matter 50 kg per palm every year
KARNATAKA_PRE = (170, 120, 400)
KARNATAKA_POST = (330, 200, 800)
KARNATAKA_FYM_KG = 50

# Kerala guidance: (label, N, P2O5, K2O) in grams per palm per year
KERALA_SITUATIONS = {
    "k1": ("Young palm, 3 months after planting", 50, 32, 120),
    "k2": ("Young palm, 1st year", 167, 107, 400),
    "k3": ("Young palm, 2nd year", 334, 214, 800),
    "k4": ("Adult palm, average management", 340, 170, 680),
    "k5": ("Adult palm, good management", 500, 320, 1200),
    "k6": ("Hybrid / high-yielding palm, irrigated", 1000, 500, 2000),
    "k7": ("Hybrid / high-yielding palm, rainfed", 500, 320, 1200),
}

FERTILISER_PLANS = {
    "tnau": "Tamil Nadu schedule (TNAU): straight fertilisers by age of palm",
    "karnataka": "Karnataka (TNAU): 4th year, pre-monsoon and post-monsoon doses",
    "kerala": "Kerala guidance (TNAU): nutrient dose by situation",
}


def _product_rows(grams, palms):
    """grams = dict name -> (label, grade, grams per palm). Returns table rows."""
    rows = []
    for _, (label, grade, per_palm) in grams.items():
        rows.append({
            "name": label, "grade": grade,
            "per_palm_g": per_palm, "total_kg": per_palm * palms / 1000.0,
        })
    return rows


def _from_nutrients(n, p, k, grades):
    """Convert grams of N, P2O5, K2O into grams of urea, super phosphate and potash."""
    return {
        "urea": ("Urea", grades["urea"], n / (grades["urea"] / 100.0)),
        "ssp": ("Super phosphate (SSP)", grades["ssp"], p / (grades["ssp"] / 100.0)),
        "mop": ("Muriate of potash (MOP)", grades["mop"], k / (grades["mop"] / 100.0)),
    }


def fertiliser_plan(plan, stage, palms, grades):
    """Return the dose per palm and for the whole garden."""
    result = {"plan": plan, "plan_label": FERTILISER_PLANS[plan], "palms": palms, "grades": grades,
              "sections": [], "organic": None, "nutrients": None}
    if plan == "tnau":
        label, compost, urea, ssp, mop = TNAU_SCHEDULE[stage]
        result["stage_label"] = label
        result["organic"] = {"label": "Compost / farmyard manure", "per_palm_kg": compost,
                             "total_kg": compost * palms}
        grams = {
            "urea": ("Urea", grades["urea"], urea),
            "ssp": ("Super phosphate (SSP)", grades["ssp"], ssp),
            "mop": ("Muriate of potash (MOP)", grades["mop"], mop),
        }
        n = urea * grades["urea"] / 100.0
        p = ssp * grades["ssp"] / 100.0
        k = mop * grades["mop"] / 100.0
        result["nutrients"] = {"N": n, "P2O5": p, "K2O": k}
        result["sections"].append({"title": "Fertiliser for one year", "rows": _product_rows(grams, palms)})
        result["source"] = "Cultivation Guide, chapter 06: TNAU Tamil Nadu schedule (grams per palm per year)."
        result["formula"] = ("The grams per palm come straight from the TNAU table. "
                             "Whole garden = grams per palm x number of palms, divided by 1,000 to get kilograms.")
    elif plan == "karnataka":
        result["stage_label"] = "4th year"
        result["organic"] = {"label": "Farmyard manure / compost (every year)", "per_palm_kg": KARNATAKA_FYM_KG,
                             "total_kg": KARNATAKA_FYM_KG * palms}
        pre = KARNATAKA_PRE
        post = KARNATAKA_POST
        total = tuple(a + b for a, b in zip(pre, post))
        result["nutrients"] = {"N": total[0], "P2O5": total[1], "K2O": total[2]}
        result["sections"].append({"title": "Pre-monsoon dose",
                                   "rows": _product_rows(_from_nutrients(*pre, grades), palms),
                                   "nutrients": {"N": pre[0], "P2O5": pre[1], "K2O": pre[2]}})
        result["sections"].append({"title": "Post-monsoon dose",
                                   "rows": _product_rows(_from_nutrients(*post, grades), palms),
                                   "nutrients": {"N": post[0], "P2O5": post[1], "K2O": post[2]}})
        result["source"] = ("Cultivation Guide, chapter 06: Karnataka recommendation on the TNAU nutrient page "
                            "(4th year: N 170, P 120, K 400 g pre-monsoon and N 330, P 200, K 800 g post-monsoon).")
        result["formula"] = ("Fertiliser (g) = nutrient needed (g) / (grade % / 100). Example: 170 g N / 0.46 = 370 g urea. "
                             "Whole garden = grams per palm x number of palms / 1,000.")
    else:  # kerala
        label, n, p, k = KERALA_SITUATIONS[stage]
        result["stage_label"] = label
        result["nutrients"] = {"N": n, "P2O5": p, "K2O": k}
        result["sections"].append({"title": "Fertiliser for one year",
                                   "rows": _product_rows(_from_nutrients(n, p, k, grades), palms)})
        result["source"] = "Cultivation Guide, chapter 06: Kerala guidance on the TNAU nutrient page (g per palm per year)."
        result["formula"] = ("Fertiliser (g) = nutrient needed (g) / (grade % / 100). Example: 500 g N / 0.46 = 1,087 g urea. "
                             "Whole garden = grams per palm x number of palms / 1,000.")
    # one combined table for the whole year (adds the sections together, e.g. pre- + post-monsoon)
    combined = {}
    for section in result["sections"]:
        for row in section["rows"]:
            item = combined.setdefault(row["name"], {"name": row["name"], "grade": row["grade"],
                                                     "per_palm_g": 0.0, "total_kg": 0.0})
            item["per_palm_g"] += row["per_palm_g"]
            item["total_kg"] += row["total_kg"]
    result["year_rows"] = list(combined.values())
    return result


# ---------------------------------------------------------------------------
# 3. IRRIGATION WATER PLANNER
# Source: Cultivation Guide, chapter 05 (Irrigation Management).
#   Basin: TNAU, 410 litres per palm per irrigation; days between irrigations by region and month;
#          TNAU adds about 30-40% extra water for losses in channels.
#   Drip (TNAU): litres per palm per day for adult palms by region, month and water availability.
#   Drip (ICAR-CPCRI): about 32-40 litres per palm per day (66% of open-pan evaporation).
# TNAU's "Western" and "Eastern" regions are the regions of Tamil Nadu; ask your KVK which suits you.
# ---------------------------------------------------------------------------

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
REGIONS = {"western": "TNAU Western region", "eastern": "TNAU Eastern region"}
AVAILABILITY = {"normal": "Normal water availability", "moderate": "Moderate water scarcity",
                "severe": "Severe water scarcity"}
BASIN_LITRES = 410
BASIN_EXTRA_PERCENT = (30, 40)
CPCRI_DRIP_LITRES = (32, 40)

# month number (1-12) -> days between basin irrigations
BASIN_INTERVAL = {
    "western": {2: 6, 3: 6, 4: 6, 5: 6, 1: 7, 8: 7, 9: 7, 6: 9, 7: 9, 10: 9, 11: 9, 12: 9},
    "eastern": {**{m: 5 for m in range(3, 10)}, **{m: 8 for m in (10, 11, 12, 1, 2)}},
}


def _drip_row(first, second, third):
    return {"normal": first, "moderate": second, "severe": third}


# month number -> litres per palm per day for (normal, moderate, severe)
DRIP_TNAU = {
    "western": {
        **{m: _drip_row(65, 45, 22) for m in (2, 3, 4, 5)},
        **{m: _drip_row(55, 35, 18) for m in (1, 8, 9)},
        **{m: _drip_row(45, 30, 15) for m in (6, 7, 10, 11, 12)},
    },
    "eastern": {
        **{m: _drip_row(80, 55, 27) for m in range(3, 10)},
        **{m: _drip_row(50, 35, 18) for m in (10, 11, 12, 1, 2)},
    },
}


def water_plan(palms, region, month, availability, flow_lph=None):
    """Water needed by the garden in the chosen month, for three methods."""
    days = DAYS_IN_MONTH[month - 1]
    interval = BASIN_INTERVAL[region][month]
    rows = []

    def add(name, per_palm_low, per_palm_high, note):
        row = {"name": name, "note": note,
               "per_palm_day_low": per_palm_low, "per_palm_day_high": per_palm_high,
               "garden_day_low": per_palm_low * palms, "garden_day_high": per_palm_high * palms,
               "garden_month_low": per_palm_low * palms * days, "garden_month_high": per_palm_high * palms * days}
        if flow_lph:
            row["hours_low"] = row["garden_day_low"] / flow_lph
            row["hours_high"] = row["garden_day_high"] / flow_lph
        rows.append(row)

    basin_day = BASIN_LITRES / interval
    low = basin_day * (1 + BASIN_EXTRA_PERCENT[0] / 100.0)
    high = basin_day * (1 + BASIN_EXTRA_PERCENT[1] / 100.0)
    add("Basin irrigation (TNAU)", low, high,
        f"{BASIN_LITRES} litres per palm every {interval} days, plus 30-40% extra for channel losses "
        f"(without the extra: {basin_day:.1f} litres per palm per day).")
    drip = DRIP_TNAU[region][month][availability]
    add("Drip irrigation (TNAU)", drip, drip,
        f"{AVAILABILITY[availability].lower()}, {REGIONS[region]}, adult palms.")
    add("Drip irrigation (ICAR-CPCRI)", CPCRI_DRIP_LITRES[0], CPCRI_DRIP_LITRES[1],
        "About 66% of open-pan evaporation, equal to 32-40 litres per palm per day.")
    return {
        "palms": palms, "region": region, "region_label": REGIONS[region],
        "month": month, "month_name": MONTHS[month - 1], "days": days,
        "availability": availability, "availability_label": AVAILABILITY[availability],
        "interval": interval, "basin_events": days / interval,
        "rows": rows, "flow_lph": flow_lph,
    }


# ---------------------------------------------------------------------------
# 4. INCOME ESTIMATOR - only arithmetic on the farmer's own numbers
# ---------------------------------------------------------------------------

COST_FIELDS = [
    ("labour", "Labour and harvesting"),
    ("inputs", "Manure and fertiliser"),
    ("water", "Irrigation and power"),
    ("protection", "Plant protection"),
    ("other", "Other costs"),
]


def income_estimate(palms, nuts_per_palm, price_per_nut, costs):
    total_nuts = palms * nuts_per_palm
    gross = total_nuts * price_per_nut
    total_cost = sum(costs.values())
    profit = gross - total_cost
    result = {
        "palms": palms, "nuts_per_palm": nuts_per_palm, "price": price_per_nut,
        "total_nuts": total_nuts, "gross": gross, "costs": costs, "total_cost": total_cost,
        "profit": profit, "profit_per_palm": profit / palms,
        "cost_per_nut": (total_cost / total_nuts) if total_nuts else None,
        "break_even_price": (total_cost / total_nuts) if total_nuts else None,
        "scenarios": [],
    }
    for change in (-20, -10, 10, 20):
        new_price = price_per_nut * (1 + change / 100.0)
        result["scenarios"].append({"change": change, "price": new_price,
                                    "gross": total_nuts * new_price,
                                    "profit": total_nuts * new_price - total_cost})
    return result


# ---------------------------------------------------------------------------
# The tools list (used by the hub page, the menu chips and the related-chapter links)
# ---------------------------------------------------------------------------

TOOLS = [
    {"endpoint": "tool_planting", "icon": "📏", "title": "Planting Calculator",
     "text": "How many palms fit in your land, how many seedlings to order and how much pit-filling material you need.",
     "chapters": [("planting-method", "Planting Method"), ("land-preparation", "Land Preparation")]},
    {"endpoint": "tool_fertiliser", "icon": "🧪", "title": "Fertiliser Planner",
     "text": "Turn the TNAU, Karnataka and Kerala doses into kilograms of urea, super phosphate and potash for your garden.",
     "chapters": [("fertilizer", "Fertilizer Management")]},
    {"endpoint": "tool_water", "icon": "💧", "title": "Irrigation Water Planner",
     "text": "Compare basin and drip irrigation: litres per palm, per day and per month, and hours of pumping.",
     "chapters": [("irrigation", "Irrigation Management")]},
    {"endpoint": "tool_income", "icon": "💰", "title": "Income Estimator",
     "text": "Enter your nuts, price and costs to see income, profit and the break-even price per nut.",
     "chapters": [("harvesting", "Harvesting")]},
]


def _tool_context(endpoint):
    tool = next(t for t in TOOLS if t["endpoint"] == endpoint)
    return {"tool": tool, "tools": TOOLS}


def register_tools(app):
    """Add the /tools pages to the Flask app (called once from app.py)."""
    app.add_template_filter(indian, "indian")

    @app.route("/tools")
    def farm_tools():
        return render_template("tools.html", tools=TOOLS)

    @app.route("/tools/planting")
    def tool_planting():
        args = request.args
        mode = args.get("mode", "area")
        if mode not in ("area", "plot"):
            mode = "area"
        result, error = None, None
        if args.get("calc"):
            try:
                spacing = parse_number(args, "spacing", "Spacing between palms (m)", 3, 15)
                extra = parse_number(args, "extra", "Extra seedlings (%)", 0, 100, required=False, default=0.0)
                if mode == "area":
                    area = parse_number(args, "area", "Land area", 0.01, 100000)
                    unit = pick(args, "unit", AREA_UNITS, "area unit")
                    result = planting_by_area(area, unit, spacing, extra)
                else:
                    length = parse_number(args, "length", "Plot length (m)", 1, 100000)
                    width = parse_number(args, "width", "Plot width (m)", 1, 100000)
                    margin = parse_number(args, "margin", "Boundary margin (m)", 0, 100, required=False, default=0.0)
                    result = planting_by_plot(length, width, spacing, margin, extra)
            except ToolError as problem:
                error = str(problem)
        return render_template("tool_planting.html", mode=mode, result=result, error=error,
                               area_units=AREA_UNITS, form=args, **_tool_context("tool_planting"))

    @app.route("/tools/fertiliser")
    def tool_fertiliser():
        args = request.args
        result, error = None, None
        plan = args.get("plan", "tnau")
        if plan not in FERTILISER_PLANS:
            plan = "tnau"
        if args.get("calc"):
            try:
                palms = parse_number(args, "palms", "Number of palms", 1, 1000000)
                grades = {
                    "urea": parse_number(args, "g_urea", "Urea grade (% N)", 1, 100, required=False, default=DEFAULT_GRADES["urea"]),
                    "ssp": parse_number(args, "g_ssp", "Super phosphate grade (% P2O5)", 1, 100, required=False, default=DEFAULT_GRADES["ssp"]),
                    "mop": parse_number(args, "g_mop", "Muriate of potash grade (% K2O)", 1, 100, required=False, default=DEFAULT_GRADES["mop"]),
                }
                if plan == "tnau":
                    stage = pick(args, "stage_tnau", TNAU_SCHEDULE, "age of palm")
                elif plan == "kerala":
                    stage = pick(args, "stage_kerala", KERALA_SITUATIONS, "situation")
                else:
                    stage = None
                result = fertiliser_plan(plan, stage, palms, grades)
            except ToolError as problem:
                error = str(problem)
        return render_template("tool_fertiliser.html", plan=plan, plans=FERTILISER_PLANS, result=result,
                               error=error, form=args, tnau=TNAU_SCHEDULE, kerala=KERALA_SITUATIONS,
                               defaults=DEFAULT_GRADES, **_tool_context("tool_fertiliser"))

    @app.route("/tools/water")
    def tool_water():
        args = request.args
        result, error = None, None
        if args.get("calc"):
            try:
                palms = parse_number(args, "palms", "Number of palms", 1, 1000000)
                region = pick(args, "region", REGIONS, "region")
                month = int(parse_number(args, "month", "Month", 1, 12))
                availability = pick(args, "availability", AVAILABILITY, "water availability")
                flow = parse_number(args, "flow", "Pump or source flow (litres per hour)", 1, 10000000,
                                    required=False, default=None)
                result = water_plan(palms, region, month, availability, flow)
            except ToolError as problem:
                error = str(problem)
        return render_template("tool_water.html", result=result, error=error, form=args, months=MONTHS,
                               regions=REGIONS, availability=AVAILABILITY,
                               default_month=datetime.date.today().month, **_tool_context("tool_water"))

    @app.route("/tools/income")
    def tool_income():
        args = request.args
        result, error = None, None
        if args.get("calc"):
            try:
                palms = parse_number(args, "palms", "Number of bearing palms", 1, 1000000)
                nuts = parse_number(args, "nuts", "Nuts per palm per year", 0, 1000)
                price = parse_number(args, "price", "Selling price per nut (Rs)", 0, 10000)
                costs = {key: parse_number(args, key, label + " (Rs per year)", 0, 10 ** 10, required=False, default=0.0)
                         for key, label in COST_FIELDS}
                result = income_estimate(palms, nuts, price, costs)
            except ToolError as problem:
                error = str(problem)
        return render_template("tool_income.html", result=result, error=error, form=args,
                               cost_fields=COST_FIELDS, **_tool_context("tool_income"))
