MARKET PRICES - how to switch on the real prices (about 10 minutes, one time)
===========================================================================

The Market Prices page shows ONLY prices downloaded from AGMARKNET (Government of India),
published on data.gov.in:
    "Current Daily Price of Various Commodities from Various Markets (Mandi)"
Without a key the page stays empty and says so. It never shows made-up or sample prices.

STEP 1 - Get a free API key
1. Open  https://data.gov.in  in Chrome and register / log in.
2. Open "My Account". Your API key is shown there (a long line of letters and numbers).
   If you cannot find it, the site's own guide is here:
   https://data.gov.in/help/how-use-datasets-apis

STEP 2 - Give the key to Kalpavriksha
1. In the project folder (where app.py is), create a new text file named exactly:  api_key.txt
   (In Notepad: File > Save As > "All files" > file name  api_key.txt)
2. Paste ONLY your key in it, on one line. Save.
   Do not share this file and do not upload it anywhere.

STEP 3 - Test the connection (optional but recommended)
Open CMD in the project folder and run:
    py tools\check_prices_api.py
It tells you whether the key works and shows how many coconut price records came back.

STEP 4 - Run the website
    py app.py
Open  http://127.0.0.1:5000/prices  and press the green "Refresh prices now" button.
The page also looks for new prices by itself when it is opened and the saved prices
are more than 6 hours old (it never makes you wait).

HOW TO READ THE PAGE
- "Live data"  = prices were downloaded from the source within the last 24 hours.
- "Not live"   = the last attempt failed (no internet, key problem, source down...).
                 The LAST SAVED prices stay on screen, each with the date the market
                 reported it, and the page shows the reason.
- Price date   = the date the market reported that price. Markets may report late or skip days.
- Prices are in Rs per QUINTAL (1 quintal = 100 kg), exactly as the source publishes them.
- Modal price  = the price at which most of the produce was sold.
- Karnataka is selected first. Choose "All states" to see the rest of India.
- Compare      = tick 2 to 6 rows in the table and press "Compare selected markets".
- Charts       = built from the days saved on THIS website. Day 1 has one day only, so the
                 daily chart appears after prices were saved on at least two different days
                 (or when the source returns several dates). Keep the site running now and then.

IMPORTANT LIMITS (please tell your faculty honestly)
- Only AGMARKNET data (via data.gov.in) is used. eNAM has no open data service that this
  project could use, so eNAM prices are not fetched.
- The page shows what the source reports. If a market did not report, there is no price.
- Commodity names used: "Coconut" and "Copra" (Tiptur and other Karnataka markets trade copra).
  If the source uses another spelling, edit COMMODITIES at the top of price_data.py.
- Price history is only as long as the data saved on this laptop.

FILES
  price_data.py      downloads, checks and saves the prices (database table market_prices)
  prices.py          the /prices page and the "Refresh now" button
  price_charts.py    the small charts
  templates/prices.html
  tools/check_prices_api.py   connection test
Prices are stored in kalpavriksha.db (same file as the shop). Delete that file to start fresh.
