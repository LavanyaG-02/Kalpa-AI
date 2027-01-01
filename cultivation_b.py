"""
content_cultivation_b.py - Cultivation Guide chapters 05 to 08.
(See content.py for the simple rules used to write the text.)
"""

from sources import *

CHAPTERS_B = [

# =====================================================================
# 05. IRRIGATION MANAGEMENT
# =====================================================================
dict(
    slug="irrigation",
    number="05",
    icon="💧",
    title="Irrigation Management",
    card_text="Provide adequate water, especially during dry periods, and avoid waterlogging.",
    tagline="How much water coconut needs at each stage, how to use basin and drip irrigation, and how to save water with mulching and husk burial.",
    sources=[TNAU_CROP, CPCRI_SOIL, TNAU_DROUGHT, TNAU_NUTRIENT],
    parts=[

("Why irrigation matters",
"""Coconut is a thirsty crop. A palm keeps producing leaves, flower clusters and nuts all through the year, and each stage needs water. Dry spells cause **button shedding**, smaller nuts and fewer bunches - and because a nut takes about 12 months to develop, the effect of a dry spell is seen in yield many months later.

Good irrigation does four things:
1. keeps the palm growing steadily through the dry season;
2. reduces button shedding and increases nut size;
3. allows fertiliser to be taken up (fertiliser does not work in dry soil);
4. when done right, saves water, labour and money.

This chapter follows TNAU and ICAR-CPCRI recommendations. Their tables were prepared for specific regions of Tamil Nadu and Kerala. Karnataka farmers should use them as a **guide** and confirm the exact schedule with their local KVK or Horticulture Department."""),


("Water needs at different growth stages",
"""| Stage | Irrigation advice | Source |
| **Nursery** | Water once every **three days**; avoid waterlogging | TNAU |
| **Newly planted seedlings (year 1)** | With drip: irrigate on **alternate days**. Never let the seedling dry out in its first dry season | TNAU |
| **Young palms (year 2 until maturity)** | With drip: irrigate **twice a week** | TNAU |
| **Adult bearing palms** | Follow the drip or basin schedules in this chapter, with more water in the hot months | TNAU, ICAR-CPCRI |
| **Palms in flowering and nut-setting** | Do not allow water stress; irrigate on schedule in the dry season | TNAU |

!tip: Plan irrigation by **season**, not by calendar date alone. The hot, dry months (roughly February to May in many regions) need the most water."""),


("Traditional (basin) irrigation",
"""In **basin irrigation**, a circular bund or basin is made around each palm and filled with water from a channel or pipe. It is the traditional method in many gardens.

### TNAU recommendation: 410 litres per palm per irrigation
| Region and months | Frequency of irrigation |
| Western region: February-May | Every **6 days** |
| Western region: January, August, September | Every **7 days** |
| Western region: June, July, October-December | Every **9 days** |
| Eastern region: March-September | Every **5 days** |
| Eastern region: October-February | Every **8 days** |

TNAU advises adding about **30-40% extra water** with basin irrigation to cover the losses in channels.

### Advantages and limits of basin irrigation
- It is simple and needs little equipment.
- It uses a lot of water. ICAR-CPCRI reports that the efficiency of traditional irrigation is only about 30-50%, because much of the water is lost in channels, evaporation and deep percolation.
- On sandy soils, much of the water drains below the roots quickly."""),


("Drip irrigation",
"""**Drip irrigation** delivers water slowly to the root zone through pipes and emitters. It is now widely recommended for coconut.

### Benefits
- ICAR-CPCRI reports application efficiency of about **90%** for drip, compared with 30-50% for traditional irrigation. The same area can therefore be irrigated with much less water.
- It reduces weeds, labour and fertiliser loss.
- It allows **fertigation** (giving fertiliser along with water).
- It is practical on sloping and sandy land.

### Design points
- On sandy soils, ICAR-CPCRI recommends **at least six emitters** per palm so that the wet zone is wide enough.
- Keep emitters about the same distance from the trunk as the active root zone; do not water only at the trunk.
- Use filters; clean them regularly.
- Flush the lines and check emitters for blockage.

### TNAU drip schedules for adult palms (litres per palm per day)
**Western region**

| Months | Normal water availability | Moderate scarcity | Severe scarcity |
| February-May | 65 | 45 | 22 |
| January, August, September | 55 | 35 | 18 |
| June, July, October-December | 45 | 30 | 15 |

**Eastern region**

| Months | Normal water availability | Moderate scarcity | Severe scarcity |
| March-September | 80 | 55 | 27 |
| October-February | 50 | 35 | 18 |

### ICAR-CPCRI approach
ICAR-CPCRI suggests drip at about **66% of open-pan evaporation**, equal to about **32-40 litres per palm per day**, starting in **November**, when the available soil moisture falls to about 50%.

!fact: Two research institutes give different litres-per-day figures because they come from different soils, regions and assumptions. Use these tables to understand the scale of water needs and ask your KVK which schedule suits your soil and rainfall."""),


("Irrigation frequency and signs of water stress",
"""### How to decide when to irrigate
- Follow the table for your region as a base.
- Dig a small hole near the edge of the basin. If the soil is dry to a depth of about a hand's length, the palm needs water.
- Increase the water in the hottest months; reduce it after rain.
- Water early in the morning or in the evening to reduce evaporation.

### Signs of too little water
- Button (young nut) shedding (TNAU links it to drought).
- Smaller nuts and fewer bunches.
- Drooping, dry leaves and leaf tips, and a thin crown.

### Signs of too much water or poor drainage
- Yellowing of leaves.
- Soft, rotten roots near the surface.
- Water stays in the basin for a long time.
- More disease in the crown and trunk base."""),


("Water conservation: mulching and husk burial",
"""[[fig:husk-burial|Figure 12. Husk burial and mulching store monsoon water and keep the soil cool during the dry season.]]

In sandy soils, rain water drains quickly. Organic mulch and buried husks hold water around the roots.

### Husk or coir pith burial
ICAR-CPCRI notes that a fully soaked husk can hold **5-6 times its weight in water**, and that about 100,000 husks contain potash equal to 1 tonne of muriate of potash.

| Method | TNAU | ICAR-CPCRI |
| Quantity | 100 husks per palm, concave side upwards, or 25 kg coir pith | Husks layered concave side up |
| Where | Circular trenches **30 cm wide and 60 cm deep at 1.5 m radius** from the palm, or trenches 3 m from the palm, 45 cm deep and 150 cm wide, between two rows of palms | Circular trenches 2.5 m from the trunk, 0.5 m wide and deep; or an interspace trench about 4 m x 3 m x 0.7 m acting as a water reservoir |

TNAU describes husk or coir-pith burial as a way to overcome drought and button shedding, as the soaked husk preserves monsoon rain.

### Mulching
| Material | TNAU (basin of 1.8 m radius) | ICAR-CPCRI (basin of 2 m radius) |
| Coconut husks | 100 husks, convex side upwards | 250-300 husks in two layers (lower concave up, upper convex up); lasts 5-7 years |
| Dried coconut leaves | 15 leaves | 20-25 leaves; applied September-May; lasts 1-2 years |
| Coir pith | Up to 10 cm height | About 10 cm thick (roughly 50 kg per palm); composted pith preferred; lasts 4-5 years |

### Cover crops
- Grow **cowpea or sunnhemp** in the basin during June-August and plough them in when about 50% of plants are flowering (ICAR-CPCRI).
- Cowpea sown at about 100 g seed per 2 m radius basin yields about 23 kg of green biomass; sunnhemp about 25 kg.
- Cover crops protect the soil, reduce weeds and add nitrogen and organic matter.

!tip: Husk burial and mulching are among the cheapest ways to improve water use. Start with the husks from your own garden."""),


("Preventing waterlogging",
"""- Keep drainage channels open and clean.
- Do not irrigate heavily just before or during the rainy season.
- In low land, plant on raised mounds.
- After heavy rain, check the basin and remove standing water.
- Avoid ploughing when the soil is very wet.
- Remember that coconut roots need air: waterlogged soil encourages root rot, bud rot and other diseases."""),


("Irrigation and fertiliser - fertigation",
"""Fertiliser dissolved in water goes straight to the roots. TNAU recommends **fertigation monthly at about 75% of the recommended dose** of fertiliser (see chapter 06). Use fertilisers that dissolve fully and filter the water to avoid blockage in the emitters."""),


("Irrigation notes for Karnataka",
"""- Planting is recommended in **May-June** with pre-monsoon or monsoon rain (TNAU).
- In the **interior dry districts**, where bore-well water is limited, drip irrigation with mulching is especially useful.
- In the **coastal and Malnad regions**, heavy monsoon rain makes drainage and husk burial/mulching for the dry months more important.
- Hybrids such as **Chandrasankara** are drought susceptible (ICAR-CPCRI) and need summer irrigation.
- Ask your KVK about subsidies or schemes for drip irrigation in your district."""),


("Common mistakes, checklist and questions",
"""### Common mistakes
- Irrigating only the trunk, not the root zone.
- Giving a large amount of water once a month instead of regular smaller amounts.
- Irrigating without drainage in the rainy season.
- Not irrigating hybrids and dwarfs in summer.
- Allowing emitters to clog.
- Neglecting mulch and husk burial on sandy soil.

### Irrigation checklist
- Water source and pump ready.
- Drip or basin system maintained.
- Schedule prepared for each season.
- Mulch or husk burial done before the dry season.
- Drainage channels open.

Q: How many litres does an adult palm need in summer?
A: TNAU's western-region drip schedule gives about 65 litres per palm per day in February-May under normal water availability (80 litres in the eastern region from March-September). ICAR-CPCRI suggests about 32-40 litres per day for drip at 66% of pan evaporation. Ask your KVK for the figure that suits your soil.

Q: Is drip irrigation worth the cost?
A: ICAR-CPCRI reports about 90% efficiency compared with 30-50% for traditional methods, so it saves water, particularly on sandy soil. It also allows fertigation.

Q: Can I use bore-well water?
A: Yes, but test the water for salts. Very salty water will harm the soil and palm over time.""")
    ],
),

# =====================================================================
# 06. FERTILIZER MANAGEMENT
# =====================================================================
dict(
    slug="fertilizer",
    number="06",
    icon="🧪",
    title="Fertilizer Management",
    card_text="Use soil-test-based nutrient management and apply organic manure and recommended fertilizers.",
    tagline="What nutrients the palm needs, how much to apply at each age, how to apply them, and how to recognise deficiencies.",
    sources=[TNAU_NUTRIENT, TNAU_CROP, CPCRI_SOIL, SHC, TNAU_PEST],
    parts=[

("Why nutrient management matters",
"""A coconut palm gives nuts continuously. Each bunch removes nutrients - especially **potassium** - from the soil. Unless these nutrients are put back, yields fall. At the same time, wrong or excessive fertiliser wastes money and can harm the soil.

Good nutrient management means:
1. knowing what the soil already contains (soil test),
2. giving the palm what it needs at each age,
3. mixing **organic manure** and **chemical fertiliser**,
4. applying at the right time and place,
5. watching the palm for signs of deficiency."""),


("Essential nutrients and their roles",
"""Plants need many nutrients. The main ones, and their roles in coconut, are:

| Nutrient | Type | Role in the palm |
| **Nitrogen (N)** | Major | Growth of leaves and shoots; green leaf colour |
| **Phosphorus (P)** | Major | Root growth, flowering and nut formation |
| **Potassium (K)** | Major | Nut size, copra and oil quality, water balance, disease resistance. Coconut removes a lot of potassium |
| **Magnesium (Mg)** | Secondary | Part of chlorophyll; needed for leaf colour |
| **Calcium (Ca)** | Secondary | Cell strength; acid soil correction with lime |
| **Sulphur (S)** | Secondary | Protein formation; copra quality |
| **Boron (B)** | Micro | Flower and leaf development; spear leaf opening |
| **Zinc, iron, manganese, copper** | Micro | Needed in small amounts for enzymes and leaf colour |

### How NPK is written
Fertiliser recommendations are written as **N : P2O5 : K2O** in grams per palm per year. For example, 500 : 320 : 1,200 g means 500 g nitrogen, 320 g phosphorus (as P2O5) and 1,200 g potassium (as K2O). You then convert these to the fertiliser you buy (see the worked example below)."""),


("Organic manures and biofertilisers",
"""Organic matter improves water holding, soil life and nutrient supply. This is especially important in sandy coconut soils, where organic carbon is very low.

| Source | Recommendation (TNAU, ICAR-CPCRI) |
| **Farmyard manure (FYM) or compost** | **50 kg per palm per year**; for Karnataka, 12.5 tonnes per hectare before planting and then 50 kg per palm every year. In Kerala guidance, 15-25 kg per palm per year (June-July) from the second year where soils are low in organic matter |
| **Neem cake** | 5 kg per palm per year is advised for several problems, including eriophyid mite management and stem bleeding prevention |
| **Green manure (sunnhemp)** | About 50 g seed per palm sown in the basin and incorporated before flowering |
| **Cowpea** | Sown in the basin in June, incorporated at about 50% flowering |
| **Gliricidia** | Planted in interspaces and pruned several times a year (ICAR-CPCRI); can supply about 88% of the nitrogen, 27% of the phosphorus and 13% of the potassium need |
| **Vermicompost** | Can meet the whole nitrogen requirement and 39-49% of the phosphorus, with the balance of potash from fertiliser (ICAR-CPCRI) |
| **Coir pith compost** | Per tonne of coir pith: 5 kg urea, 5 bottles of *Pleurotus* spawn and 10 kg rock phosphate; heap for about 1 month (TNAU) |
| **Palm waste recycling** | Place waste in trenches 0.5-0.75 m wide and 0.3-0.5 m deep, 2-2.5 m from the trunk; rotate the side each year (TNAU) |
| **Biofertiliser mix** | 50 g Azospirillum + 50 g Phosphobacteria (or 100 g Azophos) + 50 g VAM, mixed into compost or FYM and applied near the feeding roots every 6 months. Keep away from chemical fertilisers and pesticides (TNAU) |

!tip: Compost your own coconut leaves, husk and weeds. This is cheaper than buying manure and returns potassium to the soil."""),


("Recommended doses by age",
"""### Tamil Nadu schedule (TNAU) - straight fertilisers, grams per palm per year
| Age of palm | Compost (kg) | Urea (g) | Super phosphate (g) | Muriate of potash (g) |
| 6th month after planting | 10 | - | - | - |
| 2nd year | 20 | 300 | 500 | 500 |
| 3rd year | 30 | 600 | 1,000 | 1,000 |
| 4th year | 40 | 900 | 1,500 | 1,500 |
| 5th year onwards | 50 | 1,200 | 2,000 | 2,000 |

For hybrid coconut in coastal Tamil Nadu, TNAU gives 1,000 : 500 : 2,000 g N : P2O5 : K2O per palm per year. TNAU's crop production page gives the full dose for an adult palm as **50 kg organic matter, about 1.2-1.3 kg urea, 2 kg super phosphate and 2 kg muriate of potash**, in **two equal splits (June-July and December-January)**.

### Karnataka (TNAU nutrient page)
- Organic matter: FYM/compost at 12.5 t/ha before planting and then 50 kg per palm every year.
- Fertiliser is divided into **pre-monsoon and post-monsoon** doses. For the 4th year, the blanket recommendation is N 170, P 120, K 400 g (pre-monsoon) and N 330, P 200, K 800 g (post-monsoon).
- **Magnesium sulphate:** 0.5 kg per palm for bearing trees in coastal areas.
- **Lime:** apply 15 days before fertiliser in September-October where needed.

### Kerala guidance (TNAU nutrient page) - grams per palm per year
| Situation | N | P2O5 | K2O |
| Adult palm, average management | 340 | 170 | 680 |
| Adult palm, good management | 500 | 320 | 1,200 |
| Hybrids / high-yielding, irrigated | 1,000 | 500 | 2,000 |
| Hybrids / high-yielding, rainfed | 500 | 320 | 1,200 |
| Young palm, 3 months | 50 | 32 | 120 |
| Young palm, 1st year | 167 | 107 | 400 |
| Young palm, 2nd year | 334 | 214 | 800 |

!warn: The recommendations of different states differ because soils, rainfall and management differ. Use the soil-test result and your KVK's advice to choose between them."""),


("Worked example - converting N, P and K into fertiliser",
"""Suppose your recommendation is **500 g N, 320 g P2O5 and 1,200 g K2O** per palm per year. Fertiliser bags show their nutrient percentage, so you divide the nutrient quantity by the percentage.

| Nutrient needed | Fertiliser | Typical grade | Calculation | Amount per palm per year |
| 560 g N (TNAU adult dose) | Urea | 46% N | 560 / 0.46 | About 1,217 g (about 1.2 kg) |
| 320 g P2O5 | Super phosphate | About 16% P2O5 | 320 / 0.16 | 2,000 g (2.0 kg) |
| 1,200 g K2O | Muriate of potash | 60% K2O | 1,200 / 0.60 | 2,000 g (2.0 kg) |

This matches the TNAU adult dose of about 1.2-1.3 kg urea, 2 kg super phosphate and 2 kg muriate of potash. Always **check the grade printed on the bag**, because it can differ."""),


("How and when to apply",
"""### Timing (TNAU)
- **Rainfed gardens:** two splits - one-third in **April-June** and two-thirds in **September-October**.
- **Irrigated gardens:** three or four equal doses in **April-May, August-September, December and February-March**.
- **Organic manure:** June-July.
- **Lime/dolomite:** April-May. **Magnesium sulphate:** August-September.
- **Fertigation:** monthly, at 75% of the recommended dose.

### Method of application
1. Open a **circular basin 10 cm deep** around the palm after the monsoon sets in, with a radius of about **1.8-2.0 m**.
2. Spread the fertiliser evenly in the basin. Spread the manure with it.
3. Mix lightly into the soil and cover.
4. Irrigate if the soil is dry.
5. Phosphorus: superphosphate is mixed into the basin soil; DAP can be given through drip where water quality is good.

!tip: Do not apply fertiliser on very dry soil or just before very heavy rain. Both waste the nutrients."""),


("Nutrient deficiency symptoms and corrections",
"""Look at the **oldest leaves** for nitrogen, phosphorus and magnesium problems, and at the **youngest leaves** for iron and manganese problems. The table is from TNAU.

| Nutrient | Symptoms | Correction (TNAU) |
| **Nitrogen** | Yellowing starts at the tip of the oldest leaves and moves to the base; older leaves turn golden yellow | 2% urea foliar spray three times at fortnightly intervals; or 1-2 kg urea per tree to the soil; or 1% urea root feeding (200 ml twice a year) |
| **Phosphorus** | Purple leaves, sluggish growth, upright leaves, premature shedding of leaves | 2% DAP foliar spray twice at fortnightly intervals; or 5 kg FYM per tree; or 1% DAP root feeding |
| **Magnesium** | Broad yellow bands along the edges of the oldest leaves with green centres; older leaves bronzed and dry | 1-2 kg magnesium sulphate per tree per year to soil; or 200 ml of 0.2% magnesium sulphate by root feeding twice a year |
| **Boron** | Hooked leaves, zigzag leaflets, spear leaf fails to open, dead flower clusters and nuts | 50 g borax per tree, twice at monthly intervals after first symptoms. Age-wise soil doses: 1-year-old 5-10 g; 2-3 years 15-20 g; 4 years and above 30-50 g every 2 years |
| **Sulphur** | Yellow-green or orange leaflets, drooping leaves, early nut fall, rubbery copra | 2-5 kg gypsum per tree per year to soil |
| **Calcium** | Narrow white bands at the leaf edge, rusty margins, rolled leaves (in acid soils) | Lime according to the lime requirement; or 1% calcium nitrate root feeding |
| **Iron** | Yellowing between the veins of the new leaves; dead leaf tips; small leaves; linked to poor aeration or deep planting | 0.25-0.5 kg ferrous sulphate per tree per year |
| **Manganese** | Yellow new leaves with dry streaks; "frizzle top" look | 25 kg per ha manganese sulphate to soil |
| **Zinc** | Leaves reduced to about half size, narrow yellow leaflets, delayed flowering, button shedding; mostly in saline soils | 25 kg per ha zinc sulphate to soil |

**Potassium:** the TNAU page gives no separate symptom list. ICAR-CPCRI found that available potassium is very low in coastal sandy coconut soils, so a regular potash dose is the safest approach.

!warn: Leaf yellowing can also be caused by water-logging, root disease, pests or nutrient imbalance. Before treating, check drainage and look for disease (chapter 07), and take the advice of your KVK."""),


("Micronutrients and protection technology",
"""TNAU also describes:
- A **micronutrient mixture** (iron, manganese, zinc, boron and copper) at **1 kg per palm per year**, applied with FYM in Tamil Nadu.
- **Protection technology:** 650 g urea, 1 kg super phosphate and 1 kg potash with 25 kg FYM, every six months (June-July and December-January). In addition, before the rainy season: 150 g magnesium sulphate, 75 g zinc sulphate and 50 g borax with 10 kg FYM.
- **TNAU coconut tonic:** 200 ml per palm by root feeding, once every six months.

These are programmes for specific conditions. Use them on the advice of your agricultural officer."""),


("Soil-test-based nutrient management",
"""1. **Test the soil** (see chapter 02) every few years. The Soil Health Card scheme gives a card once every 3 years and includes fertiliser advice.
2. **Choose the dose** from the recommendations above, adjusting for the test result, the age of the palm, the variety (hybrids need more) and whether the garden is irrigated.
3. **Divide the dose** into the correct splits.
4. **Add organic matter every year.**
5. **Observe the palms** for symptoms and correct them promptly.
6. **Keep records** of the date, type and quantity of each application.

### Common mistakes
- Skipping potash, although it is the nutrient the palm needs most.
- Applying all fertiliser at once or in dry soil.
- Placing fertiliser against the trunk instead of in the basin.
- Using only chemical fertiliser and no organic matter.
- Applying the full adult dose to a young palm, or the same dose to every palm.
- Ignoring magnesium and boron in sandy or acid soils.

### Fertiliser checklist
- Soil tested.
- Dose chosen for the age and variety.
- Organic manure added (50 kg per palm per year for adult palms).
- Applied in splits at the correct time, in a circular basin.
- Palms observed for deficiency symptoms.

Q: Which nutrient is most important for coconut?
A: Potassium. Coconut removes a lot of it with the nuts, and sandy coconut soils are low in it (ICAR-CPCRI).

Q: Is organic manure enough on its own?
A: Organic manure is essential, but the recommended dose of nutrients usually comes from both organic and chemical sources. Some research combinations replace part of the nitrogen with green manure or vermicompost.

Q: When should I begin fertilising a young palm?
A: TNAU suggests 10 kg of compost at the 6th month after planting, and gradually higher doses from the 2nd year up to the full dose in the 5th year.""")
    ],
),

# =====================================================================
# 07. PEST AND DISEASE MANAGEMENT
# =====================================================================
dict(
    slug="pest-disease-management",
    number="07",
    icon="🛡️",
    title="Pest and Disease Management",
    card_text="Monitor trees regularly and follow recommended integrated pest and disease management practices.",
    tagline="How to recognise the major coconut pests and diseases, prevent them, and manage them using integrated, scientifically recommended methods.",
    sources=[TNAU_PEST, TNAU_DIS, CPCRI_PEST, TNAU_NUTRIENT],
    parts=[

("Overview - integrated pest management (IPM)",
"""[[fig:ipm-pyramid|Figure 13. The IPM approach: prevent first, monitor, use biological and cultural methods, and use chemicals last.]]

Coconut can be attacked by insects, mites and fungi that damage the crown, trunk, leaves and nuts. Many problems can be prevented by a clean garden and good nutrition; most can be managed if they are detected early.

**Integrated Pest Management (IPM)** means combining several methods and using chemicals only when necessary:

1. **Prevention:** healthy seedlings, balanced nutrition, good drainage, a clean garden, no trunk wounds.
2. **Monitoring:** regular inspection of the crown, spindle leaf, trunk and bunches.
3. **Cultural and mechanical methods:** destroying dead palms, hooking out beetles, removing infested leaves and nuts.
4. **Biological methods:** natural enemies, beneficial fungi and bacteria, pheromone traps.
5. **Chemicals:** the last choice, in the correct dose, on expert advice.

!fact: Most serious problems of coconut - bud rot, red palm weevil, root wilt and basal stem rot - cannot be reversed once advanced. Early detection is the key."""),


("Regular monitoring - what to check",
"""Make inspection a habit, and also check after heavy rain and before the monsoon. Look at:

- **Spindle leaf and crown:** pale, broken or rotting spear; chewed or V-shaped leaf cuts; wilting of the inner leaves.
- **Leaves:** yellowing, drying, scorched look, galleries of silk and dirt on the underside.
- **Trunk:** wounds, holes with brown fluid, reddish-brown oozing from cracks, bracket-like mushrooms at the base.
- **Nuts:** white or brown patches, cracks and warts on young nuts; premature nut fall.
- **Manure pits and dead logs:** grubs of beetles.

Keep notes of what you see and the date. If you are unsure, take a photo and show it to your KVK or plant-protection officer."""),


("Quick identification guide",
"""| What you see | Likely problem | Read in this chapter |
| V-shaped cuts in the unopened leaves; damaged spindle | Rhinoceros beetle | Pests |
| Wilting inner leaves; round holes in the trunk with brown fluid; chewed fibre | Red palm weevil | Pests |
| White patches on young nuts turning to brown triangular patches, cracks, warts | Eriophyid mite | Pests |
| Leaves dry and look scorched; silk-and-dirt galleries on the underside of leaves | Black-headed caterpillar | Pests |
| Pale spear leaf that breaks and hangs; crown rots | Bud rot | Diseases |
| Reddish-brown liquid from cracks in the trunk | Stem bleeding | Diseases |
| Brown, water-soaked patches on the spear leaf; leaves open in a fan shape | Leaf rot | Diseases |
| Outer leaves yellow and droop; ooze at the base of the trunk; brackets (mushrooms) at the base | Basal stem rot (Ganoderma / Thanjavur wilt) | Diseases |
| Flaccid, ribbed leaflets; tapering trunk; delayed flowering; low yield | Root (wilt) disease | Diseases |"""),


("Pest 1: Rhinoceros beetle (Oryctes rhinoceros)",
"""### Cause and biology
The adult beetle flies to the crown and bores into the unopened leaves and the spindle. Its grubs live and grow in rotting organic matter such as manure pits, decaying logs and dead palms, which are the breeding sites.

### How to recognise (ICAR-CPCRI)
- Fresh damage on the spindle leaves.
- When the leaves open, they show **V-shaped cuts** in a geometric pattern.
- Round, oblong holes in the flower sheath.
- Young seedlings become stunted.

### Prevention
- **Sanitation:** remove and burn dead palms, logs and other decaying matter near the plantation. Do not leave heaps of rotting material in the garden.
- Treat manure pits and compost heaps with the fungus *Metarhizium anisopliae* (TNAU).

### Management
- **Mechanical:** remove adult beetles with a metal hook during June-September, and fill the bore hole with a mixture of mancozeb and sand (about 3 g per kg, ICAR-CPCRI).
- **Prophylactic (leaf axils):** place **250 g of neem or marotti cake mixed with an equal volume of sand** in the top three leaf axils, **three times a year (May, September and December)** (ICAR-CPCRI). TNAU also suggests 150 g of neem seed powder mixed with sand (1:2) in the crown.
- **Naphthalene balls** in the leaf axil: ICAR-CPCRI says 3-4 balls (about 12 g per palm) give 45-60 days of protection; for young seedlings TNAU suggests 3 balls of 3.5 g per palm every 45 days.
- **Traps:** pheromone traps (about 1 per 2 hectares, TNAU); castor cake (1 kg soaked in 5 litres of water) in mud pots as an attractant.
- **Biological:** *Metarhizium anisopliae* on breeding sites; release of baculovirus-infected beetles (ICAR-CPCRI: 12-15 beetles per hectare at dusk; TNAU: 15 per hectare)."""),


("Pest 2: Red palm weevil (Rhynchophorus ferrugineus)",
"""### Cause and biology
The weevil lays eggs in wounds and cracks of the trunk and crown. Grubs tunnel and feed inside the palm, which weakens and often kills it. By the time damage is seen from outside, the palm is often badly damaged.

### How to recognise (ICAR-CPCRI)
- Wilting of the **inner and middle leaves**.
- Small round holes on the trunk with **brown fluid oozing**.
- Longitudinal splitting of leaf bases.
- Chewed fibre and cocoons near the base of the crown; sometimes the gnawing sound of the grubs can be heard.

### Prevention
- **Avoid wounds:** do not climb by cutting steps into the trunk. When cutting leaves, **retain about 1.2 m of the petiole** (ICAR-CPCRI).
- Treat any wound on the trunk with coal tar.
- Fill stem wounds with cement (TNAU).
- Keep the garden clean and destroy dead palms.

### Management
- **Traps:** food-baited bucket traps with ferrugineol lures, about 1 trap per hectare, hung about 2 m high and checked weekly (ICAR-CPCRI). TNAU suggests attractant mud pots with molasses or toddy, acetic acid, yeast and split tender stems.
- Fresh log traps treated with fermented toddy also attract weevils.
- **Sanitation:** split and burn dead or badly damaged palms so that the grubs are killed.
- For a palm that is already attacked, the research institutes describe chemical injection and root-feeding treatments that involve highly hazardous chemicals. These are **not reproduced here**. Contact your KVK or plant-protection officer immediately for the current recommendation.

!warn: A wilting inner crown in a palm that has holes in the trunk is an emergency. Act at once; the palm can be lost within weeks."""),


("Pest 3: Eriophyid mite (Aceria guerreronis)",
"""### Cause and biology
A tiny mite, invisible to the naked eye, lives under the perianth (the small cap at the top) of young nuts. It sucks sap from the young tissue.

### How to recognise (ICAR-CPCRI)
- The mite infests **buttons after pollination**.
- Early sign: **white longitudinal patches** below the perianth, turning into **yellow triangular patches**.
- Later the nuts show **brown fissures and warts**, shed early or remain small.

### Prevention
- Keep the palm well fed. TNAU advises extra potash and organic manure, and micronutrients such as borax, gypsum and magnesium sulphate, because well-nourished palms tolerate the mite better.
- Clean the crown and burn fallen infested nuts.
- Grow sunnhemp as an intercrop twice a year (TNAU suggests a seed rate of 30 kg per hectare).

### Management
- **Botanical sprays (ICAR-CPCRI):** 2% neem oil-garlic mixture, or azadirachtin 10,000 ppm at 0.004%. Apply in **March-April, October-November and December-January**.
  - To make 1 litre of 2% spray: 20 ml neem oil, 20 g cleaned garlic and 5 g washing soap.
  - To make 1 litre of azadirachtin spray: 4 ml of 10,000 ppm azadirachtin in 1 litre of water.
- **Root feeding:** azadirachtin 50,000 ppm at 7.5 ml, or 10,000 ppm at 10 ml, mixed with an equal volume of water (ICAR-CPCRI).
- TNAU suggests spot sprays 45 days apart, about 1 litre of spray per tree covering the top six bunches, in the non-rainy season.
- ICAR-CPCRI notes that most chemical pesticides are not currently recommended for this pest.
- Consider a variety that shows some tolerance to the mite (for example, **Kalpa Haritha**)."""),


("Pest 4: Black-headed caterpillar (Opisina arenosella)",
"""### Cause and biology
The caterpillars feed on the underside of leaflets, covering themselves with galleries of silk and their own droppings. Heavy attack makes the leaves dry up and look scorched, which reduces the food-making ability of the palm.

### When it appears
TNAU notes that incidence occurs from **November to May and from August to November, after rain**.

### Management
- **Cultural:** cut and burn the affected leaves.
- **Biological:** release the parasitoid *Goniozus nephantidis* at about **3,000 per hectare** under the trees when the caterpillars are in their 2nd or 3rd stage (host : parasitoid ratio 1 : 8).
- **Chemical:** only for severe outbreaks, especially on young palms, and only on the advice of your KVK.
- Avoid unnecessary sprays that kill natural enemies."""),


("Disease 1: Bud rot (Phytophthora palmivora)",
"""### Cause and conditions
A fungus-like organism that attacks the soft tissue of the growing point. It spreads in the rainy season with high humidity and water collecting in the crown. It can kill the palm because there is only one growing point.

### Symptoms (TNAU)
- The younger leaves turn yellow; black spots appear on the spindle leaf.
- The spindle withers and drops; the crown rots and the palm dies.
- In an adult palm, the spear turns pale, breaks at the base and hangs down.

### Prevention
- Keep the garden well drained and not overcrowded.
- Before the monsoon, spray the crowns of affected and neighbouring palms with **1% Bordeaux mixture** or **0.25% copper oxychloride** (pre-monsoon sprays in May and September).
- For **dwarf palms**, which are sensitive to copper, tie a sachet containing 2 g mancozeb in the top leaf axil.
- Repeat the copper spray after the monsoon sets in.

### Management (TNAU)
1. **Remove all affected crown tissue** with a clean knife.
2. **Drench the crown** with 0.25% copper oxychloride.
3. Apply **Bordeaux paste** to the cut area and protect it from rain until a new shoot emerges. To make 1 litre of paste: dissolve 100 g copper sulphate in 500 ml water and 100 g quicklime in another 500 ml, then mix the two.

!warn: Early detection decides whether the palm can be saved. Check the spindle leaf of all palms before the monsoon and after the first heavy rains."""),


("Disease 2: Stem bleeding (Thielaviopsis paradoxa)",
"""### Cause and conditions
A fungus that enters through cracks and wounds in the trunk. It spreads fastest from **July to November** (TNAU).

### Symptoms (TNAU)
- A dark reddish-brown liquid oozes from cracks and wounds.
- The inner trunk tissue rots, and the trunk may become hollow.
- Outer leaves turn yellow and fall, and nuts drop.

### Prevention
- Avoid mechanical injury to the trunk.
- In September, apply 50 kg FYM with 5 kg neem cake containing *Trichoderma* (200 g per palm per year) in the basin.
- Irrigate in summer and drain well in the rainy season.

### Management (TNAU)
1. **Chisel out all the affected tissue** carefully.
2. **Paint the wound** with 5% tridemorph or with Bordeaux paste.
3. Apply **coal tar** after 1-2 days.
4. **Burn the chiselled pieces.**
5. **Root feeding** with tridemorph is advised three times a year (April-May, September-October, January-February); ask your KVK for the current dose and method."""),


("Disease 3: Leaf rot",
"""### Symptoms (TNAU)
- Water-soaked brown patches on the spear leaves (seen in palms affected by root wilt).
- The patches enlarge and rot; the leaves open in a fan shape. In severe cases the spear fails to open.

### Management (TNAU)
- **Physical:** remove the rotten portions from the spear and the two adjacent leaves.
- **Chemical:** pour either **hexaconazole 2 ml** or **mancozeb 3 g** in 300 ml water per palm at the base of the spindle leaf. Mild infections may need 2-3 rounds.
- **Crown sprays** in January, April-May and September, with 1% Bordeaux mixture, 0.5% copper oxychloride or 0.4% mancozeb, taking care to spray the spindle leaf."""),


("Disease 4: Basal stem rot / Thanjavur wilt (Ganoderma)",
"""### Cause and conditions
Caused by fungi of the genus *Ganoderma*. They attack the base of the trunk and roots and are often linked to poor soil conditions.

### Symptoms (TNAU)
- The outer leaves wither, turn yellow and droop.
- Reddish-brown liquid oozes from cracks at the base of the trunk.
- The bark becomes brittle and peels.
- Bracket-like mushrooms appear at the base. The palm eventually dies.

### Management (TNAU)
- **Cultural:** remove and destroy affected palms. Grow green manure and plough it in at flowering.
- **Biological:** *Pseudomonas fluorescens* (200 g per palm) and *Trichoderma viride* (200 g per palm per year); 200 g Phosphobacter and 200 g Azotobacter mixed with 50 kg FYM per palm; FYM 50 kg plus neem cake 5 kg every six months with fertilisers.
- **Chemical (on expert advice):** sulphur dust in a trench about 4 ft from the trunk; chiselling bleeding patches and protecting them with tridemorph followed by hot coal tar; root feeding with a fungicide; a Bordeaux mixture drench within 1.5 m of the trunk. Ask your KVK for the current dose."""),


("Disease 5: Root (wilt) disease",
"""### Cause and spread
A disease caused by a phytoplasma (a tiny organism related to bacteria), spread by insects such as the lace bug and plant hopper. It is also called Kerala wilt and is reported mainly from Kerala and neighbouring regions. It rarely kills the palm outright but greatly reduces yield.

### Symptoms (TNAU)
- Leaflets become flaccid and ribbed, leaves shrink.
- The trunk tapers; flowering is delayed.
- Leaflets die and the roots decay; buttons and young nuts shed.

### Management (TNAU)
- **Cultural:** remove palms that give fewer than 10 nuts a year; grow green manure (cowpea, sunnhemp) in April-May and plough it in during September-October; irrigate regularly and drain well; apply recommended fertilisers.
- On sandy soils, add magnesium (500 g MgO per palm per year; magnesite on acid soils).
- Apply 50 kg FYM or green manure and 5 kg neem cake per palm per year, in basins about 10 cm deep at a 2 m radius.
- **Plant tolerant varieties:** Kalpasree, Kalparaksha, Kalpa Sankara (see *Coconut Varieties*)."""),


("Biological control agents - summary",
"""| Agent | Used against | Notes |
| *Metarhizium anisopliae* (fungus) | Rhinoceros beetle grubs in manure pits and breeding sites | Apply to decaying material |
| Baculovirus-infected beetles | Rhinoceros beetle | Released at dusk (12-15 beetles/ha) |
| Pheromone traps | Rhinoceros beetle, red palm weevil | Check and replace lures regularly |
| *Goniozus nephantidis* (parasitoid wasp) | Black-headed caterpillar | About 3,000 per hectare at larval stage 2-3 |
| Neem products (cake, oil, azadirachtin) | Beetles, mite, general pests | Cake in leaf axils; sprays for mite |
| *Trichoderma viride* | Stem bleeding, basal stem rot | With neem cake and FYM |
| *Pseudomonas fluorescens* | Basal stem rot | With FYM |

Natural enemies work best when broad-spectrum sprays are avoided."""),


("Safe agricultural practices",
"""{SAFETY}

### Good practice when using any plant-protection product
- Use only products **registered for coconut** in India, in the dose written on the label.
- Buy from a licensed dealer; keep the bill and the label.
- Wear gloves, a face mask and full-sleeve clothes; wash after spraying.
- Do not spray against the wind, in strong sun, or just before rain.
- Never mix products that the label does not allow to be mixed.
- Do not eat, drink or smoke while spraying.
- Keep products locked away from children and animals, and never in food or drink bottles.
- Dispose of empty containers safely, away from water sources.
- Respect waiting periods before harvesting tender nuts or nuts for consumption.
- Prefer neem-based, biological and cultural methods where they are recommended.""".replace("{SAFETY}", SAFETY_NOTE)),


("Seasonal calendar - what to do and when",
"""This calendar collects the timings given by TNAU and ICAR-CPCRI. Regional timing may differ, so adjust it with advice from your KVK.

| Month | Action |
| **January** | Crown spray against leaf rot where needed (January, April-May and September); neem-oil/azadirachtin spray period against mite (December-January); stem-bleeding root feeding (January-February) |
| **March-April** | Mite spray period (March-April); stem-bleeding root feeding (April-May) |
| **April-May** | Crown spray against leaf rot; stem-bleeding root feeding |
| **May** | Neem cake and sand in top three leaf axils (against rhinoceros beetle); **pre-monsoon copper or Bordeaux spray on crowns (bud rot)** |
| **June-September** | Hook out rhinoceros beetles; watch for **stem bleeding (spreads fastest July-November)** |
| **September** | Second pre-monsoon copper spray round; apply FYM + neem cake with *Trichoderma* around the palm; neem cake in leaf axils; stem-bleeding root feeding (September-October) |
| **October-November** | Mite spray period (October-November) |
| **November-May and August-November** | Watch for black-headed caterpillar, especially after rain |
| **December** | Neem cake and sand in leaf axils (third round) |"""),


("Common mistakes, checklist and questions",
"""### Common mistakes
- Not inspecting the crown until the palm is already wilting.
- Leaving dead palms, logs and manure heaps near the garden.
- Wounding the trunk when climbing or cutting leaves.
- Spraying chemicals without a diagnosis.
- Using the wrong dose, or ignoring the label and the safety rules.
- Using copper sprays on dwarf crowns.
- Ignoring plant nutrition - weak palms are attacked more.

### Pest and disease checklist
- Garden clean; no dead palms or rotting logs.
- No trunk wounds; leaf stalks cut with 1.2 m retained.
- Crown inspected regularly, especially before and after monsoon.
- Neem cake and sand applied in leaf axils (May, September, December).
- Pre-monsoon crown spray planned.
- Traps and natural enemies used where recommended.
- KVK contacted at the first sign of a serious problem.

Q: What is the most dangerous coconut problem?
A: Those that kill the growing point or the whole palm: bud rot, red palm weevil and basal stem rot. Early action decides whether the palm can be saved.

Q: How can I prevent bud rot?
A: Keep good drainage, avoid overcrowding, and spray the crown with 1% Bordeaux mixture or 0.25% copper oxychloride before the monsoon (May and September) - with mancozeb sachets for dwarf palms (TNAU).

Q: Can I use only neem for all pests?
A: Neem helps against beetles and mites, but it will not cure every problem. Use the recommended mix of prevention, biological, cultural and, when necessary, chemical methods on expert advice.

Q: Where can I get my palm checked?
A: Your nearest Krishi Vigyan Kendra (KVK), the Department of Horticulture, an agricultural university or ICAR-CPCRI.""")
    ],
),

# =====================================================================
# 08. HARVESTING
# =====================================================================
dict(
    slug="harvesting",
    number="08",
    icon="🥥",
    title="Harvesting",
    card_text="Harvest coconuts at the appropriate maturity stage according to their intended use.",
    tagline="When coconuts are ready, how to harvest tender and mature nuts safely, how to dry copra, and how to store and grade the produce.",
    sources=[TNAU_HARVEST, TETRA_HARVEST, TNAU_PROC, TNAU_CROP, CDB],
    parts=[

("Overview",
"""Harvesting is the stage where a year of work turns into income. The time and the way a coconut is harvested decide its quality and price. A coconut can be harvested **tender** (for drinking water), **mature** (for copra, oil and kitchen use) or as a **seed nut**, and the correct stage is different for each.

This chapter explains the maturity stages, how often to harvest, safe harvesting methods, post-harvest handling, copra making, storage, grading and the factors that affect yield."""),


("Maturity stages and what to harvest",
"""[[fig:maturity-timeline|Figure 14. Months from flower opening to the ideal harvest stage for each use.]]

| Use | Age of nut (months after flower opening) | Source |
| **Tender coconut (for water)** | **7 to 8 months** (TNAU); 7-9 months (Tetra Pak handbook) | TNAU; Tetra Pak |
| **Good-quality coir fibre** | About **11 months** | TNAU |
| **Mature nuts: copra, oil, culinary** | About **12 months** (10-13 months in Tetra Pak) | TNAU; Tetra Pak |
| **Seed nuts** | About **12 months**; harvested February-August | TNAU |

### Signs of maturity
- The husk of a mature nut turns from green to brownish; the nut sounds different when tapped, as the water has decreased.
- The climber taps the lowest bunch to judge maturity (TNAU).
- Harvest only bunches that are ready. Check against your records of bunch opening dates, if you have them.

!tip: Mark a bunch with its opening date, if possible, and harvest by age, not by guess. A nut harvested at 7-8 months for tender water and a nut at 12 months for copra are totally different products."""),


("Harvesting intervals and number of harvests",
"""- TNAU states that harvests come **every 30 to 45 days**, averaging about **eight harvests a year**.
- The Tetra Pak Coconut Handbook notes that a normal bearing palm produces about **one harvestable bunch a month** - about **14 bunches a year in tall** and **16 in dwarf varieties** - and that copra harvests are usually done every **45 to 90 days**, collecting bunches that are 10 to 13 months old at once. The Asian and Pacific Coconut Community (APCC) recommends 45-day cycles for mature nuts with high copra and oil recovery.
- Each bunch has **5 to 15 nuts**, and farmers typically take 2-3 bunches per palm in each round.

| Source | Harvest cycle |
| TNAU | 30-45 days; about 8 harvests a year on average |
| Tetra Pak (copra harvests) | 45-90 days |
| APCC recommendation | 45 days for best copra and oil recovery |

!fact: Harvesting too early gives low-quality copra; harvesting too late leads to nut fall and germination in the bunch. Many farmers choose a regular cycle that suits local practice and labour availability - ask your KVK what is common in your area."""),


("Harvesting methods",
"""| Method | How it works | Points to note |
| **Climbing** | A trained climber climbs with a foot rope, a climbing device or a ladder | Allows the climber to inspect the crown for pests and disease. Carving steps in the trunk weakens it and admits pests - avoid this |
| **Pole with sickle (long bamboo pole with a knife)** | Where palms are short, bunches are cut from the ground with a long pole | Safer and faster for dwarf palms |
| **Power-tiller-operated ladders and climbing equipment** | Mechanical aids for climbing | Reduce effort and risk |
| **Climbing cycles / devices** | Device-assisted climbing | Provide safer climbing for trained workers |

### Good harvesting practice (TNAU)
- The climber **taps the lowest bunch to test maturity**, then cuts it at the base of the stalk.
- **Do not cut green leaves.** This reduces yield.
- **Lower tender-nut bunches by rope** so that nuts are not damaged.
- Do not injure the trunk; wounds invite red palm weevil and stem bleeding.

### Safety
- Use trained climbers and proper equipment.
- Do not allow harvesting during storms or wet, slippery conditions.
- Keep people away from the area below the palm while bunches are cut.
- Consider insurance schemes for coconut climbers if available in your area."""),


("Tender coconut harvesting and handling",
"""**Tender coconut** is harvested at **7-8 months** (TNAU) or 7-9 months (Tetra Pak), when the nut contains the most sweet water.

### Handling steps (Tetra Pak handbook)
1. Cut the bunch and lower it by rope.
2. Transport bunches whole and remove the nuts at the selling or processing point, as this limits damage.
3. **Trim the husk** to reduce weight and make the nut easy to hold. Export nuts are trimmed with sharp knives and cut into shape.
4. For long-distance trade, trimmed nuts are dipped briefly in a 1-2% sodium metabisulphite solution (up to three minutes) to prevent browning and mould; oxalic acid or blanching can partly replace this. This is an industrial practice; follow food-safety rules.
5. Pack nuts individually in polypropylene or HDPE bags, put them in boxes and **pre-cool them to below 4 degrees C**.
6. Transport them chilled, with an unbroken cold chain.

!tip: For local sales, a quick sale after harvest gives the best quality. Dwarfs and dual-purpose hybrids are especially suited to tender-nut sales."""),


("Mature coconut harvesting and post-harvest handling",
"""- Harvest mature nuts at about **12 months** (TNAU).
- After the bunch is cut, collect the nuts promptly. Gather them in a single layer on dry ground.
- **Seasoning:** some farmers keep nuts on dry ground for about three weeks to a month, which makes dehusking and paring easier. The Tetra Pak handbook notes that nuts ripened this way for about a month improve in kernel quality and reduce rubbery copra. Dry ground is preferred because nuts germinate in damp conditions.
- **Dehusking:**
  - Manual dehusking: the nut is driven onto a pointed steel spike and the husk is levered off. This is dangerous - take care.
  - **Mechanical dehuskers** can process about 300-1,200 nuts per hour (Tetra Pak).
- Keep the husk: it is valuable for coir (chapter on uses).
- Keep whole mature nuts **upright** during storage (TNAU).

### Seed nuts
- Tall-variety seed nuts can be stored for 2-3 months before sowing, but dwarf and hybrid nuts should be sown within 10-15 days (TNAU)."""),


("Copra making and drying",
"""**Copra** is dried coconut kernel. The goal is to reduce moisture from about 50% in the fresh kernel to about **5-6%** (TNAU's harvest page; another TNAU page gives 6-7%) so that mould cannot grow. Poor drying causes mould, and moulds such as *Aspergillus flavus* can produce **aflatoxin**, which is harmful to humans and animals.

### Steps
1. Dehusk the nuts and split them in half.
2. Drain and discard (or collect) the coconut water.
3. Dry the halves in the sun, a kiln or a hot air dryer, with the cups facing upward.
4. When the kernel separates from the shell, scoop it out and continue drying to the target moisture.
5. Sort, grade and bag the copra.

### Drying methods (TNAU)
| Method | Time | Notes |
| **Sun drying** | About 8 days | Traditional. Dirt, dust and cloudy weather lower quality |
| **Closed solar dryer** | 3-4 days | Reduces contamination |
| **CPCRI batch cabinet dryer (100 nuts)** | About 3 days | Small-scale |
| **Kiln, small holder (400 nuts per batch)** | About 36 hours over 4 days | Indirect heating |
| **Smoke-free dryer, medium holding (1,000 nuts per batch)** | 24 hours | Shell-fired furnace |
| **Electrical dryer (1,000 nuts per batch)** | 28 hours | Electric heating |
| **Large holder kiln (3,500-4,000 nuts per batch)** | - | For big farms |

### Ball copra
Ball copra is superfine and sold at a premium. It is made from **fully mature nuts stored for 10-12 months**, until the kernel detaches from the shell as a ball. ICAR-CPCRI has developed dryers with heat treatments that shorten the process.

!warn: Do not dry copra on bare soil or leave it uncovered at night or in the rain."""),


("Storage",
"""| Product | Storage advice | Source |
| **Copra** | Dry to the target moisture; store in polythene tar-coated gunny bags, up to 6 months | TNAU |
| **Copra stored longer than three months** | Dry to about 4% moisture, avoid heap storage, use netted polythene or gunny bags | TNAU |
| **Whole mature nuts** | Keep upright in a dry, ventilated place | TNAU |
| **Seed nuts** | Tall: 2-3 months before sowing; dwarf and hybrid: sow within 10-15 days | TNAU |
| **Tender nuts** | Sell quickly, or keep cool (below 4 degrees C) for trade | Tetra Pak |

### Storage pests
Pests such as the **ham beetle** and the **saw-toothed grain beetle** can cause **more than 15% loss after six months** of storage (TNAU). Keep the store clean, dry and ventilated, and inspect copra regularly."""),


("Grading",
"""Copra grading is based on moisture, foreign matter and black (spoiled) copra. TNAU gives maximum limits of **10%, 2% and 5%** respectively for these three. Standards for particular types of copra:

| Type | Key limits (TNAU) |
| **Good-quality copra** | Moisture 6%; oil 71%; acid value 2.5; foreign matter 0.5%; mouldy cups 5%; wrinkled cups 5%; black copra 1% |
| **Milling copra** | Moisture 6% maximum; foreign matter 1.0% maximum; mouldy or black kernels 10% maximum; wrinkled kernels 10% maximum; chips 10% maximum |
| **Edible ball copra** | Diameter at least 75 mm; moisture 1% maximum; foreign matter 0.2% maximum; mouldy or black kernels 2% maximum; wrinkled kernels 10% maximum; chips 1% maximum |

Tender coconuts are usually graded by size and appearance; mature nuts by size and weight. Sort them before sale to obtain better prices."""),


("Yield and factors affecting yield",
"""### Typical yields (TNAU)
| Type | Nuts per palm per year |
| Dwarf | 70-80 |
| Tall | 80-100 |
| Hybrid | 100-130 |
| Overall average | 80-100 |

About **6,000 nuts of tall varieties make one tonne of copra** (TNAU).

### Factors that affect yield
| Factor | How it affects yield |
| **Variety and planting material** | High-yielding varieties and hybrids bear more |
| **Age of palm** | Yield rises to full bearing at about 10-12 years and later declines |
| **Water** | Dry spells cause button shedding and small nuts |
| **Nutrition** | Potassium, magnesium and boron are especially important |
| **Pests and diseases** | Mite, weevil, bud rot and root wilt reduce yield or kill palms |
| **Spacing and shade** | Overcrowded or shaded palms yield less |
| **Soil and drainage** | Poor drainage and low organic matter reduce yield |
| **Harvest practice** | Cutting green leaves or wounding the trunk reduces yield |
| **Management and records** | Palms receiving regular care yield more |

### Keeping records
Note the yield of each palm and each plot every harvest. Palms that give very few nuts (for example fewer than 10 a year in root-wilt areas, TNAU) may need to be replaced."""),


("Marketing, common mistakes and questions",
"""### Selling your produce
- Decide in advance whether to sell tender nuts, mature nuts, copra, or processed products.
- Compare prices at local markets and processing units before selling.
- Selling in groups through a farmer producer organisation can improve prices.
- Kalpavriksha's Market Prices page (coming soon) will help with this.

### Common mistakes
- Harvesting immature nuts for copra.
- Cutting green leaves or damaging the trunk.
- Drying copra on bare ground or in poor weather.
- Storing damp copra, which develops mould and aflatoxin.
- Dropping bunches instead of lowering them by rope.
- Not keeping records.

### Harvest checklist
- Correct maturity for the intended use.
- Safe harvesting with trained workers.
- Bunches lowered, not dropped.
- No green leaves cut; no trunk wounds.
- Copra dried to 5-6% moisture (4% for storage over 3 months).
- Clean, dry, ventilated storage.
- Records kept.

Q: How often can I harvest?
A: TNAU gives 30-45 days (about eight harvests a year). The Tetra Pak handbook notes copra harvests every 45-90 days, and the APCC recommends 45 days for mature nuts.

Q: When is a coconut ready for tender coconut water?
A: About 7-8 months after flower opening (TNAU); the Tetra Pak handbook gives 7-9 months.

Q: How do I know that copra is dry enough?
A: The target moisture is about 5-6%. The kernel should be hard, light and should separate easily from the shell. Use a moisture meter if you can.

Q: How many nuts make a tonne of copra?
A: About 6,000 nuts of tall varieties (TNAU).""")
    ],
),

]