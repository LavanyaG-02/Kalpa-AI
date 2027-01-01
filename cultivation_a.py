"""
content_cultivation_a.py - Cultivation Guide chapters 01 to 04.
(See content.py for the simple rules used to write the text.)
"""

from sources import *

CHAPTERS_A = [

# =====================================================================
# 01. CLIMATE AND SOIL
# =====================================================================
dict(
    slug="climate-soil",
    number="01",
    icon="🌦️",
    title="Climate and Soil",
    card_text="Coconut grows well in warm, humid tropical climates with suitable drainage and soil conditions.",
    tagline="The temperature, rainfall, humidity, sunlight and soil that a coconut palm needs - and how to judge if your land is suitable.",
    sources=[TNAU_SEASON, FAO, CPCRI_SOIL, TNAU_CROP],
    parts=[

("Why climate and soil come first",
"""A coconut palm lives and bears fruit in the same spot for 50 years or more. You cannot move it if the place turns out to be unsuitable. This is why checking **climate and soil before planting** is the most important decision a coconut farmer makes.

Climate (temperature, rain, humidity, sunlight) cannot be changed by the farmer. Soil can be improved in some ways, but not fully. So the farmer should select the site first, and then use irrigation, drainage and manuring to fill the gaps.

In this chapter you will learn:
- the ideal temperature, rainfall, humidity and sunlight for coconut;
- how latitude and altitude affect the palm;
- the soils in which coconut grows well, and the importance of soil pH and drainage;
- a simple checklist for judging your own land."""),


("Climatic requirements at a glance",
"""[[fig:climate-ranges|Figure 8. Climate and soil ranges suitable for coconut (TNAU, FAO EcoCrop). The best values are marked.]]

| Factor | Requirement | Source |
| Temperature | 20 to 32 degrees C; **about 27 degrees C mean annual temperature is best**. Yield falls when the mean temperature falls below about 21 degrees C | TNAU |
| Rainfall | About **1,000 mm** per year is enough if **well distributed**; up to about **3,000 mm** is suitable with good drainage. Kerala conditions prefer 1,300-2,300 mm | TNAU |
| Relative humidity | **80-85%** is best. In Karnataka, monthly mean humidity should not fall below about 60% | TNAU |
| Sunshine | Plenty of sunlight; does not grow well under shade or in cloudy conditions | TNAU |
| Latitude | Within about 23 degrees north and south of the equator for commercial growing | TNAU |
| Altitude | Usually up to about 600 m; sometimes up to 900 m | TNAU |
| Soil pH | About 5.0 to 8.0 | TNAU |

!fact: FAO EcoCrop notes that the lowest temperatures a coconut palm can tolerate for long periods are about 10 degrees C for the palm, 15 degrees C for leaves and 20 degrees C for flowers. Good yields also need only a small difference between day and night temperatures."""),


("Temperature",
"""Coconut is a **tropical** crop. It grows best in the warm conditions of the coastal and low-lying regions of south India.

- The suitable range is **20 to 32 degrees C**, and a **mean annual temperature of about 27 degrees C** is ideal (TNAU).
- Below about 21 degrees C the yield falls (TNAU). Flowers are the most sensitive part: FAO notes that flowers tolerate temperatures of about 20 degrees C or higher, while leaves can survive down to about 15 degrees C and the whole palm to about 10 degrees C for long periods.
- Large swings between day and night temperature are unfavourable. Coastal belts, where the sea moderates temperature, are therefore very good for coconut.

!tip: If your area experiences winter nights below 15 degrees C, or is far from the equator and at high altitude, check with your KVK before planting. Coconut will survive but yield and nut quality may suffer."""),


("Rainfall and water supply",
"""### How much rain is needed?
TNAU states that a total of about **1,000 mm** per year is sufficient **if it is evenly distributed through the year**. Higher rainfall, up to about **3,000 mm**, is also suitable if the distribution varies somewhat and the soil drains well. Kerala conditions are described as best at about 1,300-2,300 mm.

### Distribution matters more than total
A palm that receives 1,500 mm in only four months and then a long dry spell will suffer unless it is irrigated. Dry spells cause:
- button (young nut) shedding,
- smaller nuts,
- fewer bunches in the following months, because the effect of stress shows up several months later.

### Too much water is also harmful
Heavy rain on poorly drained land leaves water standing around the roots. Coconut roots need air, so long periods of standing water cause yellowing and invite diseases. Good drainage is required even in high-rainfall areas.

### Practical guidance
- In **rainfed** gardens in drier regions, conserve rain water with basins, mulching and husk burial (see chapter 05).
- In gardens where there is a **long dry season**, irrigation is almost always needed, especially for hybrids and dwarfs.
- Plan a reliable water source (well, bore well, canal or farm pond) **before** planting."""),


("Relative humidity",
"""The best relative humidity for coconut is **80-85%** (TNAU). FAO EcoCrop says humidity of 84-97% supports good production, with about 63% as the minimum and the monthly mean not falling below 60%. For Karnataka, TNAU specifies that monthly mean humidity should not fall below about 60%.

- High humidity favours growth of the palm, but it also favours many **pests and diseases** (TNAU). This is why bud rot spray schedules are timed before the monsoon.
- In dry interior regions, humidity is low for part of the year. There, drip irrigation and mulching help the palm to cope."""),


("Sunlight",
"""Coconut is a sun-loving plant. TNAU states that the palm requires plenty of sunlight and does not grow well under shade or in cloudy conditions. FAO notes that coconut uses the C3 pathway of photosynthesis.

### Practical points
- Plant at the recommended spacing (7.5 m x 7.5 m). Closer spacing leads to shading and more disease.
- Do not plant coconut under big trees or in the shadow of buildings.
- In mixed gardens, choose intercrops and shade-loving crops only where the palm crowns are widely spaced and mature (see chapter 04)."""),


("Latitude and altitude - where is coconut grown?",
"""- **Latitude:** TNAU says commercial cultivation is within about 23 degrees north and south of the equator. FAO notes the most suitable climates are between 10 degrees north and south, and that coconut is generally grown within 26 degrees.
- **Altitude:** usually up to about **600 m** above sea level in Tamil Nadu, Kerala and Karnataka, and sometimes up to 900 m (TNAU). FAO gives 700-950 m as a general limit.

### Karnataka regions
Karnataka has several different coconut zones:
- **Coastal districts** (such as Dakshina Kannada and Udupi) - warm, humid, with heavy monsoon rain.
- **Malnad** - high rainfall; drainage is important.
- **Interior dry regions** (such as Tumakuru and Hassan, where the famous Tiptur and Arsikere coconut belts lie) - lower rainfall, so irrigation from bore wells or tanks is common.

The same variety may behave differently in these regions. Ask your KVK about the varieties recommended for your taluk (see *Coconut Varieties*)."""),


("Soil types suitable for coconut",
"""Coconut is grown in many soil types. TNAU lists the following as suitable:

| Soil type | Features | Notes for the farmer |
| **Laterite soils** | Reddish, often acidic, well drained | Common in coastal Karnataka and Kerala; add organic matter and correct acidity as advised |
| **Coastal sandy soils** | Light, sandy, free-draining; low in organic carbon and nutrients | The most common coconut soil on the west and east coasts (ICAR-CPCRI). Needs regular manure and water retention measures |
| **Alluvial soils** | Deep, fertile soils near rivers | Generally very good, but check drainage |
| **Red sandy loam** | Reddish, loose, well drained | Good if irrigated |
| **Reclaimed marshy lowland soils** | Low-lying, often salty | Coconut tolerates salinity (TNAU), but drainage must be controlled |

!warn: **Heavy clay soils with poor drainage are not suitable.** Where water stands for a long time, the roots suffocate. FAO also notes that poorly drained areas are unsatisfactory unless the water level rises and falls frequently, for example near a tidal estuary."""),


("Soil pH, texture, depth and drainage",
"""### Soil pH
- Soil pH tells whether the soil is acidic, neutral or alkaline. TNAU gives the suitable range for coconut as **pH 5.0 to 8.0**.
- ICAR-CPCRI measured pH of 5.52 to 8.3 in coastal sandy coconut soils.
- If the pH is below about 5, lime or dolomite may be needed; ask your soil laboratory. The TNAU nutrient page, quoting Kerala guidance, mentions lime or dolomite at about 1 kg per adult palm per year, together with magnesium sulphate, for acid soils.

### Texture and depth
- Roots spread widely (10 m or more, FAO) and need a **deep, loose, well-aerated** soil.
- Very hard layers, rock or a high water table at a shallow depth reduce root growth.

### Drainage
- Choose land where water drains away within a short time after heavy rain.
- In low-lying land, make drainage channels (see chapter 02).

### Salinity
Coconut tolerates some salt (TNAU), which is why it grows even near the sea. Very high salinity, however, reduces growth.

### What ICAR-CPCRI found in coastal sandy coconut soils
| Property | Range reported |
| Sand | 87-95% |
| Organic carbon | 0.00-0.46% (very low) |
| Available nitrogen | 30-60 kg/ha |
| Available phosphorus | 10-25 kg/ha |
| Available potassium | 5-25 kg/ha (very low - extra potash is needed) |

These soils hold little water and few nutrients. That is why mulching, husk burial, green manure and regular manuring are so important."""),


("Site selection checklist",
"""Use this checklist before you decide to plant coconut on a piece of land.

| Question | Good answer |
| Is the climate warm and humid, with mean temperature around 27 degrees C and no regular cold spells? | Yes |
| Is annual rainfall at least 1,000 mm and well spread, or can you irrigate in dry months? | Yes |
| Is there a dependable source of water for the dry season? | Yes |
| Is the altitude below about 600 m? | Yes |
| Is the soil deep, loose and well drained, with a pH between 5.0 and 8.0? | Yes (confirm with a soil test) |
| Does rain water drain away quickly? | Yes |
| Will the palms get full sunlight? | Yes |
| Is the plot not shaded by big trees or buildings? | Yes |

### Common mistakes
- Planting in low land where water stays for days after rain.
- Planting without any assured water source in a dry zone.
- Ignoring soil testing.
- Planting at too close a spacing so that the palms shade each other.

Q: Can coconut grow in black cotton soil or heavy clay?
A: Heavy soils with poor drainage are unsuitable (TNAU). If you must plant, raise the planting site on mounds and provide strong drainage, but first take advice from your KVK.

Q: Does coconut need a lot of rain?
A: It needs regular water rather than a huge amount. About 1,000 mm evenly spread, or less with irrigation, is workable. Even distribution matters more than total.

Q: Is salty soil a problem?
A: Coconut tolerates some salinity, but high salt levels slow the growth. Test the soil and water before planting.""")
    ],
),

# =====================================================================
# 02. LAND PREPARATION
# =====================================================================
dict(
    slug="land-preparation",
    number="02",
    icon="🚜",
    title="Land Preparation",
    card_text="Prepare the land, select a suitable location and ensure proper drainage before planting.",
    tagline="From choosing the plot and testing the soil to marking the field and digging pits - the work that must be done before a seedling goes in.",
    sources=[TNAU_CROP, TNAU_NUTRIENT, SHC, TNAU_SEASON],
    parts=[

("Overview - the sequence of work",
"""Good land preparation makes planting easy, saves water, prevents waterlogging and gives the young palm a good start. Mistakes in spacing and drainage are very hard to correct later, because the palm will stay in the same place for decades.

The usual order of work is:

1. Select the land.
2. Test the soil.
3. Clear and level the land.
4. Plough or loosen the soil.
5. Arrange drainage and the water source.
6. Mark the planting points at the correct spacing.
7. Dig the pits and let them weather.
8. Fill the pits with the manure mixture before planting.
9. Book good seedlings and plan the planting date (in Karnataka, TNAU recommends May-June).

Start the preparation **well before the monsoon**, so that the pits are ready when the rains begin."""),


("Selecting the land",
"""Use the checklist in chapter 01. In addition:

- Choose land with **good access** for transport of seedlings, manure and nuts.
- Make sure there is a **water source** within reach. Plan the pipeline or channel now, especially if you will use drip irrigation.
- Check that the land is **free from water-logging** during the rains.
- Avoid land with a hard rock or hard pan layer close to the surface.
- If you are replanting an old garden, remove dead and diseased palms first and burn them; do not leave stumps in the soil, because they harbour beetles (see chapter 07).
- Check legal matters: ownership documents, boundary and any restrictions on land use."""),


("Soil testing before planting",
"""A soil test tells you the pH and nutrient status of the field, so that you know what to correct **before** planting. In India, soil testing is available through the **Soil Health Card scheme** of the Government of India, through state soil-testing laboratories, KVKs and agricultural universities.

### What the Soil Health Card reports (12 parameters)
- Macro-nutrients: nitrogen, phosphorus, potassium.
- Secondary nutrient: sulphur.
- Micro-nutrients: zinc, iron, copper, manganese and boron.
- Physical and chemical: pH, electrical conductivity (EC) and organic carbon.

### How to collect a soil sample (following the scheme's method)
1. Select a uniform portion of land. Avoid shaded spots, wet spots, areas near manure heaps and field boundaries.
2. Take small soil samples from **four corners and the centre** of the field, from a depth of about **15-20 cm** (as in the Soil Health Card method). Use a clean spade or auger.
3. Mix all samples thoroughly in a clean container.
4. Take about half a kilogram of the mixed soil, dry it in shade, put it in a clean cloth or plastic bag and label it with your name, plot and date.
5. Deliver it to the soil-testing laboratory or KVK.

!fact: Under the Soil Health Card scheme, each farm holding normally gets a card once every 3 years, and the card gives fertiliser advice based on the test.

### How to use the result
- **Low pH (acidic soil):** the laboratory may advise lime or dolomite.
- **Very low organic carbon:** plan to add more farmyard manure, compost and green manure.
- **Low nutrients** (for example potassium): plan the fertiliser schedule accordingly (chapter 06).
- **High salinity (EC):** improve drainage and use salt-tolerant management."""),


("Clearing and levelling",
"""- Clear weeds, bushes, old stumps and roots. Remove stones.
- Burn or compost cleared material away from the planting area.
- **Level** the land, or at least remove deep depressions where water collects. On slopes, follow the contour so that rain water does not run off quickly and erode the soil.
- On sloping land, build terraces or contour bunds to hold water and soil.
- Retain boundary trees only if they do not shade the planting area."""),


("Ploughing and tillage",
"""Loosening the soil lets roots grow easily and helps water enter the ground.

- Plough or dig the field to loosen the upper layer, and break big clods.
- Remove roots of perennial weeds.
- On very sandy soils, avoid excessive tillage, which dries out the soil.
- In a replanting situation, plough in green manure crops such as sunnhemp before the pits are prepared.

The pits and basin around the palm are the main zone of preparation. The area between the palms can later be used for intercropping (see chapter 04)."""),


("Drainage arrangements",
"""Even in dry areas, heavy downpours can leave water standing. A few simple arrangements prevent this.

- Dig **drainage channels** along the low side of the plot, and between rows where the land is flat. The channel should slope gently to carry water out of the garden.
- In low-lying land, raise the planting spots on **mounds** and use deeper channels.
- Keep outlets free of silt and weeds.
- In coastal or marshy land, control the water table with controlled drains.
- Remember that drainage and irrigation work together: channels can later also serve to bring water."""),


("Marking the field - layout",
"""[[fig:spacing-grid|Figure 9. Square planting at 7.5 m x 7.5 m gives about 175 palms per hectare (TNAU).]]

TNAU recommends a spacing of **25 feet x 25 feet (about 7.5 m x 7.5 m)**, which accommodates about **175 palms per hectare**. For single-row field borders, TNAU suggests about 20 feet between palms.

### How to mark the field
1. Fix a straight base line along one side of the plot, using a long rope or measuring tape.
2. Mark points every 7.5 m along the base line using sticks or pegs.
3. Measure out a second line at a right angle (90 degrees) to the first. A simple way is to use the 3-4-5 rule: measure 3 m along one line and 4 m along the other; the diagonal between the points should be 5 m.
4. Repeat to mark the whole grid of 7.5 m squares.
5. Check the lines from different directions to be sure that they are straight.
6. Leave a margin of a few metres from the boundary for the roots and crowns.

!tip: Mark the points with sticks first, check them, and only then dig. It is easy to move a stick, but impossible to move a pit."""),


("Pit preparation",
"""[[fig:planting-pit|Figure 10. Planting pit: 3 ft x 3 ft x 3 ft, filled to 2 ft (60 cm) with the manure mixture (TNAU).]]

### Pit dimensions (TNAU)
- Size: **3 feet x 3 feet x 3 feet** (about 90 cm in each direction).
- Filling: fill up to **2 feet (about 60 cm)** with a mixture of **equal parts farmyard manure, red earth and sand**. The remaining top part is left empty, so that the seedling sits low in the pit and soil can be added around it later.

For Karnataka, TNAU's nutrient advice recommends applying farmyard manure or compost at **about 12.5 tonnes per hectare before planting**, and then 50 kg per palm every year.

### Steps
1. Dig the pits at the marked points. Keep the topsoil and the subsoil in two separate heaps.
2. Leave the pits open for some time so that sunlight and air weather the soil. This helps to reduce pests and diseases in the pit.
3. Mix equal parts of well-rotted farmyard manure, red earth (topsoil) and sand.
4. Fill the pit up to 60 cm with this mixture.
5. In very sandy soils, a layer of coir pith or husk at the bottom helps hold water (ask your KVK).
6. In termite-prone soils, take local advice on safe preventive treatment.
7. Mark the pit so that it can be found easily on the planting day.

!warn: Do not use fresh, un-rotted manure in the pit. It can heat up and burn the roots and attract beetles."""),


("Pre-planting preparation checklist",
"""| Task | Done? |
| Soil tested and report read | |
| Land cleared and levelled | |
| Drainage channels made | |
| Water source ready; pipeline or drip layout planned | |
| Field marked at 7.5 m x 7.5 m | |
| Pits dug and filled with manure mixture | |
| Fence or protection against animals ready | |
| Seedlings booked from a reliable nursery (chapter 03) | |
| Planting date fixed (May-June in Karnataka, with the pre-monsoon or monsoon rains) | |
| Labour, tools and protective materials arranged | |

### Common mistakes
- Digging pits too small or too shallow.
- Filling pits with raw manure or only with soil.
- Poor marking, giving crooked rows and uneven spacing.
- Ignoring drainage in low land.
- Booking seedlings late and being forced to plant weak ones.

Q: How early should pits be dug?
A: Dig and fill them well ahead of planting so that the soil settles and weathers. Prepare them before the monsoon, so that planting can be done in May-June in Karnataka as TNAU recommends.

Q: Do I need to plough the whole field?
A: Loosening the soil helps, but the most important preparation is in the pit and basin around each palm. On sandy soils, excessive ploughing can dry out the soil.

Q: Do I have to test the soil?
A: It is strongly recommended. A soil test costs little compared with the cost of a coconut garden and avoids wrong or wasted fertiliser.""")
    ],
),

# =====================================================================
# 03. SEEDLING SELECTION
# =====================================================================
dict(
    slug="seedling-selection",
    number="03",
    icon="🌱",
    title="Seedling Selection",
    card_text="Select healthy, vigorous seedlings from reliable nurseries and suitable varieties.",
    tagline="How good seedlings are made - from selecting the mother palm and seed nuts to nursery care and choosing the right seedling for the field.",
    sources=[TNAU_CROP, TNAU_HARVEST, NIRAL],
    parts=[

("Why the seedling is so important",
"""The seedling you plant decides the next 50 years of your garden. A strong seedling from a good mother palm starts to bear earlier and gives higher yield. A weak or mixed seedling cannot be corrected later, and the loss is repeated every year.

A coconut seedling is grown from a **seed nut** - a whole mature nut planted in a nursery. This chapter explains how to select the mother palm, collect and cure the nuts, manage the nursery, and finally choose which seedlings to plant."""),


("Selecting the mother palm",
"""The seed nut inherits the qualities of its mother palm. TNAU gives these criteria for selecting a **mother palm**:

| Criterion | Recommended |
| Yield | At least **100 nuts per year** |
| Bearing habit | **Regular bearer** (not an alternate bearer) |
| Age | Generally **25 to 40 years** old. A high-yielding palm of about 15 years with a stable yield can also be selected |
| Other qualities to look for (general good practice) | Healthy, free from pests and diseases, with a straight trunk and a full crown with many leaves, bearing bunches regularly |

For **hybrids**, seed nuts must be produced by controlled pollination in an authorised seed garden. Do **not** collect nuts from hybrid palms for seed.

!warn: Never take seed nuts from weak, diseased or low-yielding palms, or from palms bearing very few nuts, just because they are near your house."""),


("Selecting and harvesting seed nuts",
"""- Seed nuts are harvested **between February and August** (TNAU), from bunches that are fully mature - about **12 months** after fertilisation (see *Coconut Tree Anatomy*).
- Choose nuts of good size and shape from healthy, fully ripe bunches. Reject nuts that are very small, malformed, cracked or damaged by pests.
- Lower the bunches by rope so that the nuts are not cracked.

### How long can seed nuts be stored?
TNAU's harvest advice says that seed nuts of **tall varieties** can be stored for **2 to 3 months** before sowing, while **dwarf and hybrid nuts should be sown within 10 to 15 days** of harvest. Another TNAU page describes curing in air and sand for 2-3 months (see below), so the practice differs between nurseries. Follow the advice of the nursery or your KVK for the variety you use."""),


("Curing the seed nuts",
"""One TNAU page describes **curing** as follows:

| Type of nut | Air curing | Sand curing |
| Tall and hybrid nuts | 1 month | 2 months |
| Dwarf nuts | Less than 1 month | 2 months |

The aim of curing is to let the nuts rest and lose some water before sowing. Nuts are kept in a shaded, airy place and later covered with sand.

!tip: Mark each lot with the mother palm number and date of harvest. If one lot performs well, you can go back to the same mother palm."""),


("Nursery site and bed preparation",
"""### Selecting the site
- Choose a place with **well-drained, coarse-textured (sandy or light) soil** near a good water source.
- Avoid heavy clay and low-lying spots where water stands.
- A light shade or shade net may be used to protect young seedlings from strong sun.

### Preparing the beds (TNAU)
1. Clear and level the plot.
2. Dig **trenches about 20-25 cm deep**.
3. Make beds with nuts planted at about **30 cm x 30 cm**; TNAU suggests **five rows of 50 nuts per bed**.
4. Keep paths between the beds for watering and inspection.
5. Provide drainage so that no water stands in the bed."""),


("Sowing and nursery management",
"""### Sowing
- Place the nuts in the trenches in the manner followed by your nursery or KVK (the position of the nut - upright or lying on its side - differs between nurseries).
- Cover them with soil as advised; do not bury them so deep that the nut cannot sprout.

### Watering
- TNAU recommends **watering once every three days**.
- Do not over-water. Constantly wet soil causes the nut to rot.

### Care in the nursery
- Remove weeds regularly.
- Check the nuts and seedlings for pests such as beetles and termites, and for rotting.
- Remove nuts that do not germinate; they only occupy space.
- Keep records of the date of sowing and germination.

### Germination
- Nuts start to germinate after about **6-8 weeks** (TNAU).
- Seedlings that sprout **early (before about 5 months)** are kept - early germination indicates vigour.
- Nuts that sprout very late or never are discarded."""),


("Seedling age and selection criteria",
"""[[fig:seedling-check|Figure 11. How to judge a seedling that is ready for the field (TNAU criteria).]]

TNAU recommends choosing seedlings **9 to 12 months after sowing** with the following qualities:

| Criterion | Recommended |
| Age | 9-12 months after sowing |
| Number of leaves | At least **6 leaves** |
| Collar girth (thickness of the stem just above the nut) | At least **10 cm** |
| Germination | Sprouted early (before 5 months) |
| Health | Free from pests, disease and rotting; green, straight and sturdy |
| Variety | True to type - from a named variety, with a nursery record |

### Rejecting poor seedlings (culling)
Reject seedlings that are:
- thin, pale yellow or stunted;
- slow to germinate;
- showing leaf spots, rotting or pest damage;
- twisted or damaged;
- without a clear variety name or nursery label.

!tip: A seedling that looks small but is expensive is not better. Judge by the criteria above, not by the price."""),


("Dwarf and hybrid seedlings",
"""- **Hybrid seedlings** come only from authorised seed gardens, and the nursery should be able to tell you the parentage (for example Chandra Sankara - Chowghat Orange Dwarf x West Coast Tall). If someone sells you "hybrid" seedlings from nuts of ordinary palms, the plants will vary widely and many will be poor.
- **Dwarf and hybrid seed nuts** are generally sown soon after harvest (TNAU: within 10-15 days).
- Tender-nut dwarfs and hybrids need good watering in the nursery and in the field.

### Where to buy seedlings
- ICAR-CPCRI and its centres,
- State Department of Horticulture nurseries,
- Coconut Development Board farms and nurseries,
- Agricultural universities,
- Certified private nurseries.

Ask for the **variety name**, **date of sowing** and the **source of the seed nuts**."""),


("Transporting and handling seedlings",
"""- Lift the seedlings carefully with the nut and roots; do not pull them by the leaves.
- Do not leave seedlings in the sun. Cover them with a wet cloth and transport them in the shade.
- Plant within a short time of lifting. Water them if they must wait.
- Do not stack seedlings in a way that crushes the leaves.
- Handle the nut carefully; a loose or cracked nut harms the seedling."""),


("Common mistakes, checklist and questions",
"""### Common mistakes to avoid
- Taking seed nuts from poor or unknown mother palms.
- Using nuts from hybrid palms as seed.
- Over-watering in the nursery, leading to rot.
- Planting very old, root-bound seedlings or very young, weak ones.
- Buying cheap seedlings without a variety name or nursery record.
- Keeping seedlings waiting for weeks before planting.

### Seedling checklist
- Variety name and source known.
- Age 9-12 months.
- At least 6 leaves.
- Collar girth at least 10 cm.
- Early germinating, healthy and sturdy.
- Free from pests and disease.

Q: Can I grow seedlings from nuts of my own palms?
A: Yes, for tall varieties, if the mother palm is selected using the criteria above (at least 100 nuts a year, regular bearer, healthy). Never use nuts of hybrid palms for seed.

Q: How long does it take for a seed nut to sprout?
A: About 6-8 weeks in the nursery. Seedlings that sprout early are the best.

Q: At what age should I plant the seedling?
A: At 9 to 12 months after sowing, with at least 6 leaves and a collar girth of at least 10 cm.

Q: Is a bigger seedling always better?
A: No. A seedling that is too old or has been kept too long in the nursery may be root-bound and establish poorly. Use the age, leaf number and girth criteria.""")
    ],
),

# =====================================================================
# 04. PLANTING METHOD
# =====================================================================
dict(
    slug="planting-method",
    number="04",
    icon="🕳️",
    title="Planting Method",
    card_text="Prepare suitable planting pits and maintain recommended spacing based on the variety and farming system.",
    tagline="When and how to plant coconut seedlings, the right spacing, and the care the palm needs in its first years.",
    sources=[TNAU_CROP, TNAU_SEASON, TNAU_NUTRIENT, TNAU_PEST],
    parts=[

("Overview",
"""Planting is a simple operation, but the way it is done affects the survival and growth of the seedling for years. The key points are: **plant at the right season, in a well-prepared pit, at the correct spacing, with the seedling placed properly, and give it care immediately afterwards.**

This chapter follows the TNAU recommendations and adds explanations of why each step is done."""),


("Planting seasons",
"""| State | Best planting season (TNAU) |
| **Karnataka** | **May-June** |
| Tamil Nadu | June-July and December-January. Other seasons are possible if irrigation and drainage are available |
| Kerala | May, with pre-monsoon rains, is ideal. April works under assured irrigation. In low-lying areas, September, after heavy rains stop |

### Why the season matters
- Planting at the start of the monsoon lets the seedling establish with natural rain, so less irrigation is needed.
- Avoid planting in the middle of heavy rain on poorly drained soil, or in peak summer without irrigation.
- If you plant in another season, **irrigation and drainage must be ready**.

!tip: In Karnataka, prepare and fill the pits before the monsoon so that planting can be done in May-June, as soon as the soil is moist."""),


("Spacing and plant population",
"""### Recommended spacing (TNAU)
- **7.5 m x 7.5 m** (25 ft x 25 ft) in a square system.
- This gives about **175 palms per hectare**.
- For single-row field borders, about **20 ft** (about 6 m) between palms.

### Why spacing is important
- The palm needs sunlight for its large crown; at closer spacing palms shade each other and yield falls.
- The roots spread widely and need water and nutrients; crowded palms compete.
- Wider spacing gives room for intercropping while the palms are young.
- Good air movement between palms reduces disease.

| Area | Palms at 7.5 m x 7.5 m |
| 1 acre (0.4 ha) | About 70 |
| 1 hectare | About 175 |
| 2 hectares | About 350 |

See Figure 9 in chapter 02 for how the grid looks."""),


("Pit filling before planting",
"""The pit should be filled before the seedling arrives. As described in chapter 02, TNAU recommends pits of **3 x 3 x 3 feet**, filled to **2 feet** with equal parts of **farmyard manure, red earth and sand**. The remaining 1 foot is left unfilled."""),


("Step-by-step planting procedure",
"""1. **Check the seedlings** against the criteria in chapter 03 and keep them in the shade until planting.
2. **Check the pit**: it should be filled to about 60 cm with the manure mixture, and the pit should be moist, not flooded.
3. **Dig a small hole in the centre** of the pit, large enough for the seed nut and roots.
4. **Place the seedling** in the hole with the nut attached, so that the nut stays buried and the **growing point and leaf bases stay above the soil**.
5. **Fill soil around the nut** and press firmly so that the seedling does not tilt. Do not bury the growing point (the bud).
6. **Keep the planting depth correct.** Planting too deep leads to poor aeration and nutrient problems (TNAU relates iron deficiency to deep planting), while planting too shallow exposes the roots to drying.
7. **Water well** immediately after planting.
8. **Place a stick or support** if needed, and tie the seedling loosely so that it stands upright.
9. **Provide shade** with dried palm leaves for the first weeks if planting is done in a hot, dry spell.
10. **Mark the planting date** and record the variety and source of the seedling.

!warn: Never cover the growing point (the central bud of the seedling) with soil. It can rot and kill the seedling."""),


("After-planting care in the first years",
"""### Watering
TNAU recommends, for young palms with drip irrigation, irrigation on **alternate days in the first year** and **twice a week from the second year** until the palms mature. Without drip, give regular basin irrigation in the dry season and ensure no water stands (see chapter 05).

### Manuring
TNAU recommends **10 kg of compost per palm at the sixth month after planting**, and then a gradually increasing dose each year (see chapter 06).

### Weeding and basin care
- Keep the basin (circle) around the seedling free of weeds.
- Open and loosen the basin gently in the rainy season.
- Mulch the basin in dry weather (chapter 05).

### Protection from pests
- **Rhinoceros beetle** attacks young seedlings. TNAU recommends 3 naphthalene balls (3.5 g each) per palm in the leaf axil every 45 days for seedlings, and keeping the garden clean (see chapter 07).
- Check the central spindle leaf regularly. A damaged spindle leaf or yellowing needs attention.
- Fence the garden against grazing animals.

### Gap filling
If some seedlings die or are weak in the first year, replace them with healthy seedlings of the same age as soon as possible, so that the palms in a garden grow evenly.

### Intercropping in the early years
See the next section."""),


("Intercropping with coconut",
"""Coconut palms are widely spaced, so the land between them can be used for other crops, especially while the palms are young. This brings extra income and uses land fully. TNAU suggests:

| Age of the palms | Suitable intercrops |
| **Up to about 7 years** (annual crops up to 5 years after planting) | Groundnut, sesamum, sunflower, tapioca, turmeric, banana. **Avoid paddy and sugarcane** |
| **7 to 20 years** | Green manure crops and fodder grasses (such as Napier and guinea grass) |
| **Above 20 years** | Annuals (groundnut, bhendi, turmeric), banana, and perennials such as cocoa, pepper, nutmeg and vanilla where the area suits them |

### Tips
- Keep a clear basin around each palm for irrigation and manuring.
- Give each intercrop its own manure and water; do not let it rob the young palm.
- Choose crops that suit your soil and market, and that you can manage.
- Do not grow crops that need heavy flooding (such as paddy) among young palms, because standing water harms the roots.
- Select shade-tolerant crops only under old, well-spaced palms."""),


("Common mistakes, checklist and questions",
"""### Common mistakes
- Planting in the wrong season without irrigation.
- Too close spacing.
- Burying the growing point of the seedling.
- Planting too deep or too shallow.
- Using raw manure in the pit.
- Leaving seedlings without water in the first dry season.
- Not controlling the rhinoceros beetle in young seedlings.
- Intercropping with paddy or sugarcane.

### Planting checklist
- Pit 3 x 3 x 3 ft filled to 2 ft with manure, red earth and sand.
- Spacing 7.5 m x 7.5 m (about 175 palms/ha).
- Seedling 9-12 months old, at least 6 leaves, collar girth at least 10 cm.
- Planting in May-June in Karnataka.
- Water immediately; drip on alternate days in year 1.
- Rhinoceros beetle protection ready.

Q: What is the best month for planting coconut in Karnataka?
A: TNAU recommends May-June.

Q: How many palms can I plant in one acre?
A: About 70 palms at 7.5 m x 7.5 m spacing (about 175 per hectare).

Q: Can I plant closer to get more nuts?
A: Closer planting is not recommended. Palms shade each other and yield per palm falls. Use intercrops for extra income instead.

Q: Should I water the seedling every day?
A: With drip irrigation, TNAU recommends alternate days in the first year. Do not allow either dryness or standing water.""")
    ],
),

]
