import os
import re
from html import escape
from flask import Flask, render_template, abort, url_for, request
from markupsafe import Markup

from content import get_articles, get_article
from shop import register_shop
from prices import register_prices
from farm_tools import register_tools
import kalpa_ai

app = Flask(__name__)

# Folder that holds the SVG diagrams used inside the articles
FIGURE_FOLDER = os.path.join(app.root_path, "templates", "figures")
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-change-me")


def render_article_body(raw_text):
    """Render the article's small Markdown-like format without extra packages."""
    lines = (raw_text or "").splitlines()
    output = []
    i = 0

    def inline(text):
        value = escape(text)
        value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
        value = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", value)
        value = re.sub(r"`([^`]+)`", r"<code>\1</code>", value)
        return value

    def is_table_row(line):
        return line.strip().startswith("|") and line.strip().endswith("|")

    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue

        # Figure references: show the SVG drawing from templates/figures/<name>.svg.
        # If a drawing file is missing, show a simple placeholder instead of a broken image.
        figure = re.fullmatch(r"\[\[fig:([a-zA-Z0-9_-]+)\|([^\]]+)\]\]", line)
        if figure:
            caption = inline(figure.group(2))
            svg_path = os.path.join(FIGURE_FOLDER, figure.group(1) + ".svg")
            if os.path.isfile(svg_path):
                with open(svg_path, encoding="utf-8") as svg_file:
                    svg_code = svg_file.read()
                output.append(
                    f'<figure class="article-figure">{svg_code}<figcaption>{caption}</figcaption></figure>'
                )
            else:
                output.append(
                    '<figure class="article-figure-placeholder"><div class="figure-symbol">🌴</div>'
                    f'<figcaption>{caption}</figcaption></figure>'
                )
            i += 1
            continue

        # Tip, fact, warning and note callouts.
        callout = re.match(r"^!(tip|fact|warn|text):\s*(.*)$", line)
        if callout:
            kind, message = callout.groups()
            css = {"tip": "tip", "fact": "fact", "warn": "warn", "text": "note"}[kind]
            title = {"tip": "Practical tip", "fact": "Key fact", "warn": "Safety note", "text": "Note"}[kind]
            output.append(
                f'<div class="article-callout {css}"><strong>{title}</strong>'
                f'<p>{inline(message)}</p></div>'
            )
            i += 1
            continue

        # Expandable question and answer pairs.
        if line.startswith("Q:") and i + 1 < len(lines) and lines[i + 1].strip().startswith("A:"):
            question = inline(line[2:].strip())
            answer = inline(lines[i + 1].strip()[2:].strip())
            output.append(
                f'<details class="article-question"><summary>{question}</summary><p>{answer}</p></details>'
            )
            i += 2
            continue

        # Headings.
        if line.startswith("### "):
            output.append(f"<h3>{inline(line[4:])}</h3>")
            i += 1
            continue

        # Markdown tables.
        if is_table_row(line):
            rows = []
            while i < len(lines) and is_table_row(lines[i].strip()):
                cells = [cell.strip() for cell in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            if len(rows) > 1 and all(re.fullmatch(r":?-{3,}:?", c or "") for c in rows[1]):
                rows.pop(1)
            if rows:
                table_html = ['<div class="table-scroll"><table><thead><tr>']
                table_html.extend(f"<th>{inline(cell)}</th>" for cell in rows[0])
                table_html.append("</tr></thead><tbody>")
                for row in rows[1:]:
                    table_html.append("<tr>")
                    table_html.extend(f"<td>{inline(cell)}</td>" for cell in row)
                    table_html.append("</tr>")
                table_html.append("</tbody></table></div>")
                output.append("".join(table_html))
            continue

        # Unordered lists.
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:])
                i += 1
            output.append("<ul>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ul>")
            continue

        # Numbered lists.
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            output.append("<ol>" + "".join(f"<li>{inline(item)}</li>" for item in items) + "</ol>")
            continue

        # Paragraph: join wrapped lines until the next block.
        paragraph = [line]
        i += 1
        while i < len(lines):
            candidate = lines[i].strip()
            if (not candidate or candidate.startswith("### ") or candidate.startswith("- ")
                or re.match(r"^\d+\.\s+", candidate) or candidate.startswith("!")
                or candidate.startswith("Q:") or is_table_row(candidate)
                or re.fullmatch(r"\[\[fig:[a-zA-Z0-9_-]+\|[^\]]+\]\]", candidate)):
                break
            paragraph.append(candidate)
            i += 1
        output.append("<p>" + inline(" ".join(paragraph)) + "</p>")

    return Markup("\n".join(output))


@app.template_filter("article_body")
def article_body_filter(value):
    return render_article_body(value)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/knowledge")
def knowledge():
    return render_template("knowledge.html", articles=get_articles("knowledge"))


@app.route("/knowledge/<slug>")
def knowledge_article(slug):
    articles = get_articles("knowledge")
    article = get_article("knowledge", slug)
    if article is None:
        abort(404)
    index = articles.index(article)
    return render_template(
        "article.html",
        article=article,
        section="knowledge",
        section_title="Knowledge Hub",
        section_url=url_for("knowledge"),
        previous=articles[index - 1] if index > 0 else None,
        next_article=articles[index + 1] if index < len(articles) - 1 else None,
    )


@app.route("/cultivation")
def cultivation():
    return render_template("cultivation.html", articles=get_articles("cultivation"))


@app.route("/cultivation/<slug>")
def cultivation_article(slug):
    articles = get_articles("cultivation")
    article = get_article("cultivation", slug)
    if article is None:
        abort(404)
    index = articles.index(article)
    return render_template(
        "article.html",
        article=article,
        section="cultivation",
        section_title="Cultivation Guide",
        section_url=url_for("cultivation"),
        previous=articles[index - 1] if index > 0 else None,
        next_article=articles[index + 1] if index < len(articles) - 1 else None,
    )


@app.route("/kalpa-ai", endpoint="kalpa_ai")
def kalpa_ai_page():
    """Kalpa AI: finds the closest passages of this website for a question (see kalpa_ai.py)."""
    language = request.args.get("lang", "en")
    if language not in kalpa_ai.UI_TEXT:
        language = "en"
    question = request.args.get("q", "").strip()[: kalpa_ai.MAX_QUESTION_LENGTH]
    results, status = kalpa_ai.get_index().search(question) if question else ([], "empty")
    for item in results:
        item["short"] = kalpa_ai.excerpt(item["text"])
    return render_template("kalpa_ai.html", ui=kalpa_ai.UI_TEXT[language], language=language,
                           languages=kalpa_ai.UI_TEXT, question=question, results=results, status=status)


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


# Products page, cart, checkout, demo payment and orders (see shop.py)
register_shop(app)

# Market Prices page: real AGMARKNET data (see prices.py and price_data.py)
register_prices(app)

# Farm Tools: four calculators for farmers (see farm_tools.py)
register_tools(app)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
