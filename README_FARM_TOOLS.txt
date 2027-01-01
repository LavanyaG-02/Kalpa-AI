FARM TOOLS - simple guide
=========================

WHAT IS NEW
  A "Farm Tools" menu item (page /tools) with four working calculators:
    1. Planting Calculator       /tools/planting    palms for your land, seedlings to order, pit materials
    2. Fertiliser Planner        /tools/fertiliser  doses per palm and kilograms for the whole garden
    3. Irrigation Water Planner  /tools/water       basin vs drip water per palm, per day, per month, pump hours
    4. Income Estimator          /tools/income      income, cost, profit and break-even price per nut

HOW TO USE (nothing new to install)
  1. Run:   py app.py
  2. Open   http://127.0.0.1:5000/tools   (or press "Farm Tools" in the menu)
  3. Choose a tool, type your numbers, press Calculate.
  Every result shows the formula and the source, and nothing you type is saved.

WHERE THE NUMBERS COME FROM
  Only from the website's own Cultivation Guide (which cites TNAU and ICAR-CPCRI):
    Planting   : chapter 02 and 04 (7.5 m x 7.5 m spacing, pit 3 x 3 x 3 ft filled to 2 ft with equal
                 parts farmyard manure, red earth and sand)
    Fertiliser : chapter 06 (TNAU Tamil Nadu table, Karnataka 4th-year doses, Kerala doses,
                 typical grades urea 46% N, super phosphate 16% P2O5, muriate of potash 60% K2O)
    Water      : chapter 05 (TNAU basin 410 litres per palm per irrigation and days between irrigations,
                 TNAU drip litres per day, ICAR-CPCRI drip 32-40 litres per day)
    Income     : only the numbers you type
  The calculators only multiply, divide and convert. They do not invent any farming figure.

HOW IT WORKS (you can explain this to your faculty)
  1. The form sends your numbers in the web address (GET).
  2. farm_tools.py checks every number (parse_number): it must be a number inside a sensible range.
     A wrong entry shows a friendly message and never crashes the page.
  3. A plain Python function does the arithmetic (for example palms = land area / (spacing x spacing)).
  4. The template shows the result, the formula and the source.
  Text typed by the user is always escaped by Jinja, so it cannot inject code into the page.

FILES
  farm_tools.py                 the tables, the calculations and the page routes
  templates/tools.html          the Farm Tools home page (4 cards)
  templates/tool_base.html      shared frame of the four tool pages
  templates/tool_planting.html, tool_fertiliser.html, tool_water.html, tool_income.html
  static/css/style.css          styles added at the end of the file (section "FARM TOOLS")
  app.py                        2 lines added (import and register_tools(app))
  templates/base.html           "Farm Tools" link added to the menu and the footer

TO CHANGE A NUMBER
  Open farm_tools.py. Each table has a comment saying which chapter it comes from.
  Change the number, then stop the site (Ctrl+C) and start it again.

HONEST LIMITS
  * Results are estimates. Soil, variety, rainfall and management change what a garden needs.
    Confirm with a soil test and your local KVK before buying fertiliser or changing irrigation.
  * TNAU's "Western" and "Eastern" regions are the regions of Tamil Nadu. Ask your KVK which
    schedule suits your district in Karnataka.
  * The Planting Calculator's area estimate (177 palms per hectare at 7.5 m) is slightly higher than
    the 175 quoted in the chapter, because it leaves no margin at the boundary. The exact-layout tab
    lets you keep a margin.
  * The Karnataka fertiliser doses are given in the chapter only for the 4th year.
