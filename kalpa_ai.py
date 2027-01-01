"""
kalpa_ai.py - the "Kalpa AI" assistant of Kalpavriksha.

WHAT IT IS (simple words)
-------------------------
Kalpa AI is a SEARCH assistant. It does not write its own answers and it does not
use the internet. It reads the Knowledge Hub and Cultivation Guide text of this
website, cuts it into small passages, and finds the passages that are closest to
the question. Every answer is therefore a passage from the website, with a link to
the exact section it came from.

HOW IT FINDS THE CLOSEST PASSAGES (the machine-learning part)
-------------------------------------------------------------
1. Every passage and the question are turned into word counts.
2. TF-IDF gives rare, meaningful words (like "weevil") a higher weight than common
   words (like "coconut", which is in almost every passage).
3. Cosine similarity measures how close the question is to each passage (0 to 1).
4. The best passages are shown. If even the best one is too weak, Kalpa AI says it
   found nothing close instead of guessing.

KANNADA AND HINDI
-----------------
The website text is written in English. A small glossary (GLOSSARY below) maps
common farming words in Kannada, Hindi and English-letter spelling (for example
"nariyal", "neeru") to the English words used in the text. So a question in
Kannada or Hindi finds the right English passage. The passage itself stays in
English, because we never translate farming advice automatically.
Have a Kannada or Hindi speaker check the glossary before the final review.

No extra Python packages are needed (standard library only).
"""

import math
import re
from collections import Counter

from content import get_articles

# --------------------------------------------------------------- settings
MAX_QUESTION_LENGTH = 300       # longer questions are cut
MAX_RESULTS = 4                 # passages shown
CHUNK_TARGET = 650              # about how many characters one passage has
TITLE_BOOST = 0.10              # extra score when the question words appear in the chapter title
UNKNOWN_WORD_WEIGHT = 0.6       # unknown words (e.g. "bitcoin") lower the score instead of being ignored
MIN_SCORE = 0.25                # below this, the best passage is "not close enough"
STRONG_SCORE = 0.35             # at or above this the match is labelled "Strong"
EXCERPT_LENGTH = 520            # characters shown on the page

STOPWORDS = set("""
a an the and or of to in on at for from by with without is are was were be been being it its this that these those
as if so than then there here what which who whom whose when where why how do does did can could should would will
shall may might must i you he she we they me my your our their about into over under between per not no yes also
any all some each more most much many very just only up down out off tell please give show need want know like
ke ki ka kaise kya kab kitna kitni kitne hai hain mein me se ko aur ho kare karen kare karna karein ek
""".split())

# word endings removed so that "irrigated / irrigation / irrigate" match each other
SUFFIXES = (
    ("ization", "iz"), ("isation", "iz"), ("izers", "iz"), ("isers", "iz"), ("izer", "iz"), ("iser", "iz"),
    ("izing", "iz"), ("ising", "iz"), ("ized", "iz"), ("ised", "iz"), ("ize", "iz"), ("ise", "iz"),
    ("ations", ""), ("ation", ""), ("ating", ""), ("ated", ""), ("ates", ""), ("ate", ""),
    ("ings", ""), ("ing", ""), ("ies", "y"), ("ied", "y"), ("ed", ""), ("es", ""), ("s", ""), ("e", ""),
)


def stem(word):
    for suffix, replacement in SUFFIXES:
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)] + replacement
    return word


def tokens(text):
    """Lower-case English words of a text, without stop-words, reduced to their stems."""
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    return [stem(w) for w in words if w not in STOPWORDS and len(w) > 1]


# ------------------------------------------------- Kannada / Hindi glossary
# Each line:  (native-script word stems, English-letter spellings, English words added to the question)
# * Native stems are matched INSIDE the question, so endings such as ನೀರಿನ / ನೀರನ್ನು still match.
# * English-letter spellings must be a whole word (so "pani" never matches "panicle").
GLOSSARY = [
    (["ನೀರ", "ನೀರಾವರಿ"], ["neeru", "neer"], "water irrigation"),
    (["पानी", "सिंचाई", "सिचाई"], ["pani", "sinchai"], "water irrigation"),
    (["ಹನಿ"], [], "drip irrigation"),
    (["ड्रिप", "टपक"], ["drip"], "drip irrigation"),
    (["ಗೊಬ್ಬರ"], ["gobbara", "gobbra"], "fertilizer manure nutrient"),
    (["खाद", "उर्वरक"], ["khad", "urvarak"], "fertilizer manure nutrient"),
    (["ಸಾವಯವ"], [], "organic manure"),
    (["जैविक"], ["jaivik"], "organic manure"),
    (["ಮಣ್ಣ"], ["mannu"], "soil"),
    (["मिट्टी", "मृदा", "मिट्टि"], ["mitti"], "soil"),
    (["ಕೀಟ"], ["keeta", "keet"], "pest insect"),
    (["कीट", "कीड़", "कीडे"], ["keet", "keede"], "pest insect"),
    (["ರೋಗ"], ["roga"], "disease"),
    (["रोग", "बीमारी"], ["rog", "bimari"], "disease"),
    (["ಕೊಯ್ಲು", "ಕೊಯ್", "ಕಟಾವು"], ["koylu", "katavu"], "harvest harvesting"),
    (["कटाई", "तुड़ाई", "तोड़"], ["katai"], "harvest harvesting"),
    (["ನಾಟಿ", "ನೆಡ", "ನೆಡು"], ["nati"], "planting spacing pit"),
    (["रोपण", "रोपाई", "लगाने", "लगाएं", "लगाना"], ["ropan", "ropai", "lagaye", "lagana", "lagayen", "lagaen", "lagaiye"], "planting spacing pit"),
    (["ಸಸಿ"], ["sasi"], "seedling nursery"),
    (["पौध", "अंकुर"], ["paudha", "paudhe"], "seedling nursery"),
    (["ಹವಾಮಾನ", "ಮಳೆ"], ["male"], "climate rainfall temperature"),
    (["जलवायु", "मौसम", "बारिश", "वर्षा"], ["mausam", "barish"], "climate rainfall temperature"),
    (["ತೆಂಗ"], ["tengu", "thengu", "tenginakayi"], "coconut palm"),
    (["नारियल"], ["nariyal"], "coconut palm"),
    (["ಎಲೆ", "ಗರಿ"], [], "leaf leaves frond"),
    (["पत्ती", "पत्ते", "पत्त"], ["patti"], "leaf leaves frond"),
    (["ಬೇರು", "ಬೇರ"], ["beru"], "root roots"),
    (["जड़", "जड"], ["jad"], "root roots"),
    (["ಕಾಂಡ"], [], "trunk stem"),
    (["तना"], ["tana"], "trunk stem"),
    (["ಹೂವು", "ಹೂ"], ["hoovu"], "flower inflorescence"),
    (["फूल"], ["phool"], "flower inflorescence"),
    (["ತಳಿ"], ["tali"], "variety varieties hybrid"),
    (["किस्म", "प्रजाति"], ["kism"], "variety varieties hybrid"),
    (["ಕುಬ್ಜ"], [], "dwarf"),
    (["बौना", "बौनी"], ["bauna"], "dwarf"),
    (["ಎತ್ತರ"], [], "tall"),
    (["ऊंचा", "लंबा", "ऊँचा"], [], "tall"),
    (["ಕೊಬ್ಬರಿ"], ["kobbari"], "copra"),
    (["खोपरा", "कोपरा"], ["khopra"], "copra"),
    (["ಎಳನೀರ", "ಎಳೆನೀರ"], ["elaneer", "ilaneer"], "tender coconut water"),
    (["नारियल पानी", "डाब"], [], "tender coconut water"),
    (["नीरा"], [], "neera sap"),
    (["ಎಣ್ಣೆ"], ["enne"], "coconut oil"),
    (["तेल"], ["tel"], "coconut oil"),
    (["ನಾರು", "ನಾರ"], [], "coir husk fibre"),
    (["जटा", "रेशा"], [], "coir husk fibre"),
    (["ಇಳುವರಿ"], ["iluvari"], "yield production"),
    (["उपज", "पैदावार"], ["upaj"], "yield production"),
    (["ಅಂತರ"], ["antara"], "spacing distance"),
    (["दूरी"], ["doori"], "spacing distance"),
    (["ಗುಂಡಿ"], ["gundi"], "pit"),
    (["गड्ढ"], ["gaddha"], "pit"),
    (["गैंडा"], [], "rhinoceros beetle"),
    (["घुन"], [], "weevil red palm weevil"),
    (["ಕೊರತೆ"], [], "deficiency"),
    (["कमी"], [], "deficiency"),
    (["ಉಪಯೋಗ", "ಪ್ರಯೋಜನ"], ["upayoga"], "uses benefits products"),
    (["उपयोग", "फायदे", "लाभ", "फ़ायदे"], ["upyog", "fayde"], "uses benefits products"),
    (["ಸಂಶೋಧನೆ"], [], "research innovation"),
    (["अनुसंधान", "शोध"], [], "research innovation"),
]

# a few everyday English words mapped to the words used in the text
ENGLISH_SYNONYMS = {
    "bug": "pest", "bugs": "pest", "insect": "pest", "insects": "pest", "worm": "pest", "worms": "pest",
    "watering": "irrigation", "water": "irrigation water", "manure": "fertilizer manure",
    "compost": "organic manure", "nutrients": "fertilizer nutrient", "npk": "fertilizer nutrient",
    "gap": "spacing", "distance": "spacing", "dig": "pit", "sapling": "seedling", "saplings": "seedling",
    "sprout": "seedling", "rain": "rainfall climate", "weather": "climate", "temperature": "climate",
    "pick": "harvest", "plucking": "harvest", "cut": "harvest", "income": "yield", "profit": "yield",
    "short": "dwarf", "type": "variety", "types": "variety", "breed": "variety", "breeds": "variety",
    "fungus": "disease", "rot": "disease", "yellow": "deficiency", "yellowing": "deficiency",
}


def glossary_terms(question):
    """Extra English words found from Kannada / Hindi / English-letter spellings in the question."""
    lowered = question.lower()
    words = set(re.findall(r"[a-z]+", lowered))
    extra = []
    for native, latin, english in GLOSSARY:
        if any(stem_ in question for stem_ in native) or any(word in words for word in latin):
            extra.append(english)
    for word in words:
        if word in ENGLISH_SYNONYMS:
            extra.append(ENGLISH_SYNONYMS[word])
    return " ".join(extra)


# ----------------------------------------------------- reading the website text
def _plain(text):
    """Remove the little markup symbols of the website's text format."""
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", text)
    text = text.replace("`", "")
    text = re.sub(r"^!(tip|fact|warn):\s*", "", text, flags=re.I)
    text = re.sub(r"^!\s*", "", text)
    return text.strip()


def _block_to_text(block):
    """Turn one block (paragraph, list, table, Q/A) of the text format into plain readable text."""
    lines = [line.strip() for line in block.splitlines() if line.strip()]
    if not lines:
        return ""
    if re.fullmatch(r"\[\[fig:[^\]]+\]\]", lines[0]):
        return ""
    out = []
    for line in lines:
        if line.startswith("|") and line.endswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                continue
            out.append(" - ".join(_plain(c) for c in cells if c))
        elif line.startswith("### "):
            out.append(_plain(line[4:]) + ":")
        elif line.startswith("- "):
            out.append("• " + _plain(line[2:]))
        elif line.startswith("Q:"):
            out.append("Q: " + _plain(line[2:]))
        elif line.startswith("A:"):
            out.append("A: " + _plain(line[2:]))
        else:
            out.append(_plain(line))
    return "\n".join(out)


def build_passages():
    """Cut every article of both sections into small passages that remember where they came from."""
    passages = []
    for section, section_name, endpoint in (
        ("knowledge", "Knowledge Hub", "knowledge_article"),
        ("cultivation", "Cultivation Guide", "cultivation_article"),
    ):
        for article in get_articles(section):
            for number, (heading, body) in enumerate(article["parts"], start=1):
                blocks = [_block_to_text(b) for b in re.split(r"\n\s*\n", body)]
                blocks = [b for b in blocks if b]
                chunks, current = [], ""
                for block in blocks:
                    if current and len(current) + len(block) > CHUNK_TARGET:
                        chunks.append(current)
                        current = ""
                    current = (current + "\n" + block).strip() if current else block
                if current:
                    chunks.append(current)
                for chunk in chunks:
                    passages.append({
                        "section": section_name,
                        "endpoint": endpoint,
                        "slug": article["slug"],
                        "article": article["title"],
                        "heading": heading,
                        "anchor": f"part-{number}",
                        "text": chunk,
                    })
    return passages


# ------------------------------------------------------------- the search index
class Index:
    def __init__(self):
        self.passages = build_passages()
        documents = []
        for p in self.passages:
            # the heading and the article title count extra: they say what the passage is about
            weighted = f"{p['article']} {p['heading']} {p['heading']} {p['text']}"
            documents.append(Counter(tokens(weighted)))
        # words of each chapter title (without the word "coconut", which is in every title)
        self.title_words = [set(tokens(p["article"])) - {"coconut", "palm"} for p in self.passages]
        count = len(documents)
        document_frequency = Counter()
        for doc in documents:
            document_frequency.update(doc.keys())
        self.idf = {w: math.log((1 + count) / (1 + df)) + 1.0 for w, df in document_frequency.items()}
        self.vectors, self.norms = [], []
        for doc in documents:
            vector = {w: (1 + math.log(c)) * self.idf[w] for w, c in doc.items()}
            self.vectors.append(vector)
            self.norms.append(math.sqrt(sum(v * v for v in vector.values())) or 1.0)

    def search(self, question):
        """Return (results, status). status: 'ok', 'empty', 'unknown'."""
        question = (question or "").strip()[:MAX_QUESTION_LENGTH]
        if not question:
            return [], "empty"
        own = tokens(question)
        words = own + tokens(glossary_terms(question))
        known = [w for w in words if w in self.idf]
        if not known:
            return [], "unknown"
        # words the user typed that never occur in our text: they count against the match
        unknown = [w for w in own if w not in self.idf]
        query = Counter(known)
        q_vector = {w: (1 + math.log(c)) * self.idf[w] for w, c in query.items()}
        unknown_weight = UNKNOWN_WORD_WEIGHT * max(self.idf.values())
        q_norm = math.sqrt(sum(v * v for v in q_vector.values()) + len(unknown) * unknown_weight ** 2) or 1.0
        scored = []
        for i, vector in enumerate(self.vectors):
            dot = sum(weight * vector[w] for w, weight in q_vector.items() if w in vector)
            if dot > 0:
                score = dot / (q_norm * self.norms[i])
                if self.title_words[i] & set(known):
                    score += TITLE_BOOST
                scored.append((score, i))
        scored.sort(reverse=True)
        results, seen = [], set()
        for score, i in scored:
            if score < MIN_SCORE:
                break
            p = self.passages[i]
            key = (p["slug"], p["anchor"])
            if key in seen:               # show each section only once
                continue
            seen.add(key)
            results.append({**p, "score": round(score, 3), "strong": score >= STRONG_SCORE})
            if len(results) == MAX_RESULTS:
                break
        return results, ("ok" if results else "unknown")


_index = None


def get_index():
    global _index
    if _index is None:
        _index = Index()
    return _index


def excerpt(text):
    """A short, readable piece of a passage."""
    text = text.strip()
    if len(text) <= EXCERPT_LENGTH:
        return text
    cut = text[:EXCERPT_LENGTH].rsplit(" ", 1)[0]
    return cut + " ..."


# ------------------------------------------------------------ page texts (3 languages)
# Short interface texts only. Please ask a Kannada / Hindi speaker to check them.
UI_TEXT = {
    "en": {
        "name": "English", "html_lang": "en",
        "title": "Kalpa AI Assistant",
        "subtitle": "Ask a coconut-farming question. Kalpa AI finds the closest passages in the Knowledge Hub and Cultivation Guide of this website.",
        "placeholder": "Type your question, e.g. How much water does a palm need?",
        "button": "Search",
        "results_title": "Closest matches from this website",
        "open": "Open this section",
        "strong": "Strong match", "fair": "Possible match",
        "none_title": "No close match found",
        "none_text": "Kalpa AI could not find a passage close to your question in this website. Try different words, or browse the pages below.",
        "browse_knowledge": "Browse Knowledge Hub", "browse_cultivation": "Browse Cultivation Guide",
        "empty": "Type a question or pick an example below.",
        "examples": "Try an example",
        "note": "Passages are shown exactly as written on this website, in English. Kalpa AI does not make up answers.",
        "language": "Language",
        "examples_list": ["How much water does a coconut palm need?", "How to control rhinoceros beetle?", "What spacing should I use for planting?"],
    },
    "kn": {
        "name": "ಕನ್ನಡ", "html_lang": "kn",
        "title": "ಕಲ್ಪ AI ಸಹಾಯಕ",
        "subtitle": "ತೆಂಗು ಕೃಷಿಯ ಬಗ್ಗೆ ಪ್ರಶ್ನೆ ಕೇಳಿ. ಈ ವೆಬ್‌ಸೈಟ್‌ನ ಜ್ಞಾನ ಕೇಂದ್ರ ಮತ್ತು ಕೃಷಿ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ನಿಮ್ಮ ಪ್ರಶ್ನೆಗೆ ಹತ್ತಿರದ ಭಾಗಗಳನ್ನು ಕಲ್ಪ AI ಹುಡುಕುತ್ತದೆ.",
        "placeholder": "ನಿಮ್ಮ ಪ್ರಶ್ನೆ ಬರೆಯಿರಿ, ಉದಾ: ತೆಂಗಿನ ಮರಕ್ಕೆ ಎಷ್ಟು ನೀರು ಬೇಕು?",
        "button": "ಹುಡುಕಿ",
        "results_title": "ಈ ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ ಹತ್ತಿರದ ಉತ್ತರಗಳು",
        "open": "ಈ ವಿಭಾಗ ತೆರೆಯಿರಿ",
        "strong": "ಬಲವಾದ ಹೊಂದಾಣಿಕೆ", "fair": "ಸಂಭವನೀಯ ಹೊಂದಾಣಿಕೆ",
        "none_title": "ಹತ್ತಿರದ ಉತ್ತರ ಸಿಗಲಿಲ್ಲ",
        "none_text": "ನಿಮ್ಮ ಪ್ರಶ್ನೆಗೆ ಹತ್ತಿರದ ಭಾಗ ಈ ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ ಸಿಗಲಿಲ್ಲ. ಬೇರೆ ಪದಗಳನ್ನು ಬಳಸಿ ನೋಡಿ ಅಥವಾ ಕೆಳಗಿನ ಪುಟಗಳನ್ನು ನೋಡಿ.",
        "browse_knowledge": "ಜ್ಞಾನ ಕೇಂದ್ರ ನೋಡಿ", "browse_cultivation": "ಕೃಷಿ ಮಾರ್ಗದರ್ಶಿ ನೋಡಿ",
        "empty": "ಪ್ರಶ್ನೆ ಬರೆಯಿರಿ ಅಥವಾ ಕೆಳಗಿನ ಉದಾಹರಣೆ ಆಯ್ಕೆಮಾಡಿ.",
        "examples": "ಉದಾಹರಣೆಗಳು",
        "note": "ಭಾಗಗಳನ್ನು ಈ ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ ಬರೆದಿರುವಂತೆಯೇ ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ತೋರಿಸಲಾಗುತ್ತದೆ. ಕಲ್ಪ AI ತನ್ನದೇ ಆದ ಉತ್ತರಗಳನ್ನು ಸೃಷ್ಟಿಸುವುದಿಲ್ಲ.",
        "language": "ಭಾಷೆ",
        "examples_list": ["ತೆಂಗಿನ ಮರಕ್ಕೆ ನೀರು ಎಷ್ಟು ಬೇಕು?", "ತೆಂಗಿಗೆ ಗೊಬ್ಬರ ಯಾವಾಗ ಹಾಕಬೇಕು?", "ತೆಂಗಿನ ಕೊಯ್ಲು ಯಾವಾಗ?"],
    },
    "hi": {
        "name": "हिन्दी", "html_lang": "hi",
        "title": "कल्प AI सहायक",
        "subtitle": "नारियल की खेती के बारे में प्रश्न पूछें। कल्प AI इस वेबसाइट के ज्ञान केंद्र और खेती मार्गदर्शिका में आपके प्रश्न के सबसे करीबी अंश खोजता है।",
        "placeholder": "अपना प्रश्न लिखें, जैसे: नारियल के पेड़ को कितना पानी चाहिए?",
        "button": "खोजें",
        "results_title": "इस वेबसाइट से सबसे करीबी परिणाम",
        "open": "यह भाग खोलें",
        "strong": "मज़बूत मेल", "fair": "संभावित मेल",
        "none_title": "कोई करीबी उत्तर नहीं मिला",
        "none_text": "आपके प्रश्न से मिलता-जुलता कोई अंश इस वेबसाइट में नहीं मिला। दूसरे शब्द आज़माएँ या नीचे दिए पेज देखें।",
        "browse_knowledge": "ज्ञान केंद्र देखें", "browse_cultivation": "खेती मार्गदर्शिका देखें",
        "empty": "प्रश्न लिखें या नीचे से कोई उदाहरण चुनें।",
        "examples": "उदाहरण",
        "note": "अंश इस वेबसाइट पर लिखे अनुसार अंग्रेज़ी में दिखाए जाते हैं। कल्प AI अपने से उत्तर नहीं बनाता।",
        "language": "भाषा",
        "examples_list": ["नारियल में कीट और रोग का नियंत्रण", "नारियल के पेड़ में खाद कब डालें", "नारियल की कटाई कब करें"],
    },
}
