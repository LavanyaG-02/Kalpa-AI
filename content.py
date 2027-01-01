"""
content.py - collects ALL the educational text of the website in one place.

The real text lives in two files so that each stays easy to read:
    content_knowledge.py     -> the 4 Knowledge Hub topics
    content_cultivation.py   -> the 8 Cultivation Guide chapters

HOW TO WRITE TEXT (very simple rules, used in both files)
---------------------------------------------------------
Each article is a Python dictionary. Its "parts" are (heading, body) pairs.
Inside a body:
    blank line              -> starts a new block
    plain text              -> a paragraph
    ### Title               -> a small sub-heading
    - text                  -> bullet list (every line of the block starts with "- ")
    1. text                 -> numbered step list (every line starts with "1. ", "2. " ...)
    | a | b |               -> table (first row is the header row)
    !tip: text              -> green "practical tip" box
    !fact: text             -> blue "key fact" box
    !warn: text             -> orange "be careful" box
    !text                   -> plain note box
    [[fig:name|Caption]]    -> shows the diagram  templates/figures/name.svg
    Q: question  /  A: answer (two lines)  -> an expandable question
    **bold** and *italic*   -> inside any text

After you change a text file, stop the website (Ctrl+C) and start it again.
"""

from content_knowledge import KNOWLEDGE
from content_cultivation import CULTIVATION

# Every article of a section, in the order they should appear
SECTIONS = {
    "knowledge": KNOWLEDGE,
    "cultivation": CULTIVATION,
}


def get_articles(section):
    """Return the list of articles of 'knowledge' or 'cultivation'."""
    return SECTIONS[section]


def get_article(section, slug):
    """Return one article (or None if the slug does not exist)."""
    for article in SECTIONS[section]:
        if article["slug"] == slug:
            return article
    return None