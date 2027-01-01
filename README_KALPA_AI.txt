KALPA AI ASSISTANT - simple guide
=================================

WHAT IT DOES
  You type a coconut-farming question in English, Kannada or Hindi
  (also English-letter spelling such as "nariyal", "neeru").
  Kalpa AI shows the 1 to 4 passages of THIS website that are closest to the question,
  with a link to the exact section of the Knowledge Hub or Cultivation Guide.

HOW TO USE (nothing new to install)
  1. Open CMD in the project folder and run:   py app.py
  2. Open http://127.0.0.1:5000/kalpa-ai   (or press "Explore Kalpa AI" in the menu)
  3. Choose the language (English / ಕನ್ನಡ / हिन्दी), type a question, press Search.
     Or press one of the example questions under the results.

HOW IT WORKS (you can explain this to your faculty)
  1. All text of the Knowledge Hub and Cultivation Guide is cut into small passages (278 passages).
  2. TF-IDF: every passage becomes a vector of weighted words. Rare, meaningful words such as
     "weevil" get a higher weight than common words such as "coconut".
  3. Your question becomes a vector in the same way, and COSINE SIMILARITY (0 to 1) says how
     close it is to each passage.
  4. The best passages are shown. If even the best one is too weak (below 0.25), Kalpa AI says
     "No close match found" instead of guessing.
  5. Kannada and Hindi: a small glossary in kalpa_ai.py (GLOSSARY) maps Kannada, Hindi and
     English-letter farming words to the English words used in the text.
  This is a retrieval (search) assistant. It does NOT generate new sentences, so it cannot
  invent farming advice. It uses no internet and no API key.

HONEST LIMITS
  * The passages are shown in English, because the website text is English. Only the page
    labels and the questions are in Kannada / Hindi. We do not machine-translate farming advice.
  * The glossary has about 60 farming words. A word that is not in the glossary is not
    understood in Kannada / Hindi (English questions work with any English word of the text).
    Please ask a Kannada and a Hindi speaker to check the glossary and the page labels in
    kalpa_ai.py (GLOSSARY and UI_TEXT) before your review.
  * It matches words, not meaning. A very short or very unusual question may give weaker matches.
  * It answers only what the website text contains. Questions about other topics show
    "No close match found".

TO ADD A KANNADA / HINDI WORD
  Open kalpa_ai.py, find GLOSSARY, and add a line like:
      (["ಕನ್ನಡ ಪದ"], ["english-letter spelling"], "english words from the website text"),
  Then stop the website (Ctrl+C) and start it again.

FILES
  kalpa_ai.py              the search engine, glossary and page texts
  templates/kalpa_ai.html  the page
  app.py                   the /kalpa-ai route
