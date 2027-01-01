"""
price_charts.py - small SVG charts for the Market Prices page (no JavaScript, no extra packages).
All text that comes from the data is escaped, so a strange market name cannot break the page.
"""

import math
from datetime import datetime
from html import escape

GREEN, DARK, GRID, MUTED, ACCENT = "#14532d", "#103b27", "#e3ecdf", "#5d6f60", "#a3cf70"


def inr(value):
    """12345.0 -> '12,345' and 1234567 -> '12,34,567' (Indian digit grouping)."""
    number = int(round(float(value)))
    sign, text = ("-" if number < 0 else ""), str(abs(number))
    if len(text) > 3:
        head, tail = text[:-3], text[-3:]
        groups = []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        if head:
            groups.insert(0, head)
        text = ",".join(groups + [tail])
    return sign + text


def dmy(iso_text):
    """2026-12-11 -> 11-12-2026"""
    try:
        return datetime.strptime(iso_text[:10], "%Y-%m-%d").strftime("%d-%m-%Y")
    except (ValueError, TypeError):
        return iso_text or ""


def _nice_ticks(low, high, count=4):
    """Round axis numbers (for example 1,200 / 1,250 / 1,300) that cover low..high."""
    if high <= low:
        high = low + max(abs(low) * 0.1, 100)
    raw = (high - low) / count
    magnitude = 10 ** math.floor(math.log10(raw))
    step = next(m * magnitude for m in (1, 2, 2.5, 5, 10) if m * magnitude >= raw)
    start = math.floor(low / step) * step
    ticks = [start]
    while ticks[-1] < high - 1e-9:
        ticks.append(ticks[-1] + step)
    return max(0, ticks[0]), ticks[-1], [t for t in ticks if t >= 0]


def line_chart(points, y_title="Rs per quintal", label_format=None):
    """points = [{'label': '2026-12-01', 'value': 4200, 'n': 3}, ...]"""
    if len(points) < 2:
        return ""
    width, height = 720, 300
    left, right, top, bottom = 70, 44, 20, 52
    values = [p["value"] for p in points]
    low, high, ticks = _nice_ticks(min(values), max(values))
    plot_w, plot_h = width - left - right, height - top - bottom

    def x(i):
        return left + plot_w * i / (len(points) - 1)

    def y(v):
        return top + plot_h * (1 - (v - low) / (high - low))

    parts = [f'<svg class="price-chart" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" role="img" '
             f'aria-label="Line chart of modal price, {escape(y_title)}" font-family="DM Sans, Arial, sans-serif">']
    for v in ticks:
        yy = y(v)
        parts.append(f'<line x1="{left}" y1="{yy:.1f}" x2="{width - right}" y2="{yy:.1f}" stroke="{GRID}"/>')
        parts.append(f'<text x="{left - 8}" y="{yy + 4:.1f}" font-size="11" fill="{MUTED}" text-anchor="end">{inr(v)}</text>')
    step = max(1, len(points) // 6)
    for i, p in enumerate(points):
        if i % step == 0 or i == len(points) - 1:
            text = label_format(p["label"]) if label_format else p["label"]
            parts.append(f'<text x="{x(i):.1f}" y="{height - 28}" font-size="11" fill="{MUTED}" text-anchor="middle">{escape(text)}</text>')
    path = " ".join(f'{"M" if i == 0 else "L"}{x(i):.1f},{y(p["value"]):.1f}' for i, p in enumerate(points))
    area = path + f' L{x(len(points) - 1):.1f},{top + plot_h} L{x(0):.1f},{top + plot_h} Z'
    parts.append(f'<path d="{area}" fill="{ACCENT}" opacity="0.25"/>')
    parts.append(f'<path d="{path}" fill="none" stroke="{GREEN}" stroke-width="2.5" stroke-linejoin="round"/>')
    for i, p in enumerate(points):
        text = label_format(p["label"]) if label_format else p["label"]
        parts.append(f'<circle cx="{x(i):.1f}" cy="{y(p["value"]):.1f}" r="4" fill="{GREEN}"><title>{escape(text)}: Rs {inr(p["value"])} '
                     f'({p["n"]} price record{"s" if p["n"] != 1 else ""})</title></circle>')
    parts.append(f'<text x="14" y="{top + plot_h / 2:.0f}" font-size="11" fill="{MUTED}" text-anchor="middle" '
                 f'transform="rotate(-90 14 {top + plot_h / 2:.0f})">{escape(y_title)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def compare_chart(rows):
    """Horizontal bars of modal price with a thin min-max line. rows are database rows."""
    if not rows:
        return ""
    rows = sorted(rows, key=lambda r: r["modal_price"], reverse=True)
    width, label_w, right = 720, 250, 90
    bar_h, gap, top = 22, 22, 24
    height = top + len(rows) * (bar_h + gap) + 18
    _, scale_max, bar_ticks = _nice_ticks(0, max(r["max_price"] for r in rows) * 1.02)
    plot_w = width - label_w - right

    def x(v):
        return label_w + plot_w * v / scale_max

    parts = [f'<svg class="price-chart" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" role="img" '
             f'aria-label="Bar chart comparing modal prices of the selected markets" font-family="DM Sans, Arial, sans-serif">']
    for v in bar_ticks:
        parts.append(f'<line x1="{x(v):.1f}" y1="{top - 8}" x2="{x(v):.1f}" y2="{height - 18}" stroke="{GRID}"/>')
        parts.append(f'<text x="{x(v):.1f}" y="{height - 4}" font-size="10.5" fill="{MUTED}" text-anchor="middle">{inr(v)}</text>')
    for i, r in enumerate(rows):
        y0 = top + i * (bar_h + gap)
        name = f'{r["market"]}, {r["district"]}'
        if len(name) > 34:
            name = name[:33] + "…"
        parts.append(f'<text x="{label_w - 10}" y="{y0 + 15}" font-size="12.5" fill="{DARK}" text-anchor="end" font-weight="700">{escape(name)}</text>')
        fill = GREEN if i == 0 else "#3d7a4a"
        parts.append(f'<rect x="{label_w}" y="{y0}" width="{max(1, x(r["modal_price"]) - label_w):.1f}" height="{bar_h}" rx="4" fill="{fill}">'
                     f'<title>{escape(name)}: modal Rs {inr(r["modal_price"])}, min Rs {inr(r["min_price"])}, max Rs {inr(r["max_price"])}</title></rect>')
        parts.append(f'<line x1="{x(r["min_price"]):.1f}" y1="{y0 + bar_h / 2}" x2="{x(r["max_price"]):.1f}" y2="{y0 + bar_h / 2}" stroke="#c58a00" stroke-width="2"/>')
        parts.append(f'<line x1="{x(r["min_price"]):.1f}" y1="{y0 + 4}" x2="{x(r["min_price"]):.1f}" y2="{y0 + bar_h - 4}" stroke="#c58a00" stroke-width="2"/>')
        parts.append(f'<line x1="{x(r["max_price"]):.1f}" y1="{y0 + 4}" x2="{x(r["max_price"]):.1f}" y2="{y0 + bar_h - 4}" stroke="#c58a00" stroke-width="2"/>')
        parts.append(f'<text x="{x(r["max_price"]) + 8:.1f}" y="{y0 + 15}" font-size="12" fill="{DARK}" font-weight="700">{inr(r["modal_price"])}</text>')
    parts.append("</svg>")
    return "".join(parts)
