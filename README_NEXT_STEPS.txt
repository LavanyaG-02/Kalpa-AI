KALPAVRIKSHA - Expanded Knowledge Hub and Cultivation Guide (final content version)

HOW TO RUN (Windows, CMD only)
1. Open the folder that contains app.py.
2. Click the address bar of the folder, type  cmd  and press Enter.
3. Run:   py app.py
4. Open Chrome and go to:   http://127.0.0.1:5000
5. To stop the site, click the CMD window and press Ctrl + C.

If Flask is missing, run once:   py -m pip install -r requirements.txt

WHAT IS INCLUDED
- 4 Knowledge Hub topics and 8 Cultivation Guide chapters, with tables,
  step-by-step procedures, question-and-answer boxes and source lists.
- 13 original SVG diagrams in templates/figures/ (shown inside the articles).
- NEW: Products shop - 18 sample products, search / category filter / sort,
  product pages, cart, checkout, DEMO payment (no card details are asked) and order lookup.
  Orders are saved in kalpavriksha.db (created automatically on first run).
  All prices are SAMPLE prices, not market rates.
- Navbar highlights Knowledge / Cultivation while you read an article.

CHECKS DONE
- All 19 pages return 200; unknown URLs show the 404 page.
- All internal links and "In this chapter" anchors work.
- No page is wider than a 390 px phone screen.
- Accuracy corrections applied to the content files (unsourced statements removed).

NOT YET BUILT (next steps, only after you approve the content)
Login/registration (not needed for now).
KALPA AI is built (search assistant, English/Kannada/Hindi). Read README_KALPA_AI.txt.
MARKET PRICES is built (real AGMARKNET prices). Read README_MARKET_PRICES.txt to switch it on.
The separate Farmer Marketplace was removed; the Products shop covers buying and selling.

CONTENT NOTE
Numbers come from the sources listed at the end of each article (TNAU, ICAR-CPCRI,
FAO EcoCrop, Tetra Pak Coconut Handbook, Coconut Development Board). Always confirm
fertiliser and pesticide doses with your local KVK before using them.

SHOP NOTES
- To reset the shop (products and orders), stop the site, delete kalpavriksha.db, and run again.
- Edit sample products/prices in shop_data.py BEFORE the first run (or after deleting the database).
