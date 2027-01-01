"""
content_knowledge.py - the four Knowledge Hub topics.
(See content.py for the simple rules used to write the text.)
"""

from sources import *

KNOWLEDGE = [

# =====================================================================
# 1. COCONUT TREE ANATOMY
# =====================================================================
dict(
    slug="anatomy",
    icon="🌴",
    title="Coconut Tree Anatomy",
    card_text="Learn about roots, trunk, leaves, flowers and fruits.",
    tagline="From the root to the fruit: how a coconut palm is built, how it grows and how long it lives.",
    sources=[TNAU_VAR, TNAU_CROP, TNAU_SEASON, FAO, TETRA_WATER, TETRA_COMP, TETRA_HARVEST],
    parts=[

("Introduction and botanical classification",
"""The coconut palm is one of the most useful plants in the world. It grows mainly in the warm, humid tropics and is the source of food, drink, oil, fibre, fuel and building material. In India it is called the **Kalpavriksha** - the tree that gives everything a person needs.

Botanically, the coconut palm is a **monocotyledon**: a flowering plant whose seed has a single seed-leaf, and whose leaves have parallel veins. Grasses, bananas and bamboos are also monocots. Because of this, the palm has no branches and no thickening bark like a mango or teak tree - it has one unbranched stem topped by a crown of leaves.

### Scientific classification

| Level | Name |
| Kingdom | Plantae (plants) |
| Group | Angiosperms - Monocots |
| Order | Arecales |
| Family | Arecaceae (the palm family, also written Palmae) |
| Genus | *Cocos* (this genus has only one species) |
| Species | *Cocos nucifera* L. |
| Common names | Coconut, Narikela (Sanskrit), Tengina mara (Kannada), Nariyal (Hindi), Thengai (Tamil), Thenga (Malayalam) |

!fact: The word *nucifera* means "nut-bearing". Botanically the coconut is not a true nut but a large fibrous **drupe** - the same type of fruit as a mango or a peach, with a stone (the shell) inside.

### Plant type and size
- Coconut is a **perennial** crop. Once planted, it stays in the same place and bears fruit year after year for decades.
- Tall varieties grow to about **15-18 m** and can live about **80-90 years**. Dwarf varieties grow to about **5-7 m** and live about **40-50 years** (TNAU). FAO EcoCrop gives the cultivated lifespan as about 50-70 years.
- A healthy palm keeps flowering and bearing nuts through the whole year."""),


("The coconut palm at a glance",
"""[[fig:palm-anatomy|Figure 1. The main parts of a coconut palm. Labels show what each part does.]]

The table below summarises the six major parts of the palm. Each part is explained in detail in the sections that follow.

| Part | Main function | Why it matters to the farmer |
| Roots | Anchor the palm; absorb water and nutrients | Manure and irrigation must reach the root zone around the palm |
| Trunk (stem) | Supports the crown; carries water and food | Wounds do not heal well and let in pests and disease |
| Leaves (fronds) | Make food by photosynthesis | Never cut green leaves - it reduces yield |
| Inflorescence | Carries male and female flowers | Each flower cluster becomes a bunch of nuts; it can also be tapped for neera |
| Flowers | Pollination and nut formation | Stress at this stage causes button (young nut) shedding |
| Fruit | Stores water, oil and food for the new plant | Source of every coconut product |"""),


("Roots - anchorage, water and nutrients",
"""### What kind of root system does coconut have?
A coconut palm does **not** have a deep tap root. Instead it has a **fibrous (adventitious) root system**: thousands of roots, all of similar thickness, grow out from the swollen base of the trunk (called the **bole**) and spread through the soil like a mat. Because the palm is a monocot, these roots do not thicken with age. Instead, old roots die and new ones keep emerging from the bole throughout the life of the palm.

### Functions
- **Anchorage:** the spreading roots hold the tall trunk upright against wind.
- **Absorption:** water and dissolved nutrients are taken up mainly through the younger, actively growing root tips.
- **Storage and transport:** roots pass water and minerals up to the crown.

### Characteristics that matter in the field
- FAO notes that coconut roots can spread **10 m or more**, depending on soil and water supply. The most active roots lie in the upper soil layers around the palm.
- This is why fertiliser and manure are applied in a **circular basin around the palm** (TNAU recommends a basin radius of about 1.8-2.0 m) and not close to the trunk.
- Coconut roots need air. Standing water for long periods suffocates the roots and invites disease, so good drainage is essential.
- Planting too deep can cause iron deficiency (TNAU links iron deficiency to poor aeration and deep planting).

!tip: When you dig a basin for manure, take care not to cut the thick roots. Open the basin to about 10 cm depth only, as TNAU advises."""),


("Trunk (stem) - the single support of the palm",
"""### Structure
The trunk is a tall, cylindrical, **unbranched** column. Along the trunk you can see ring-like scars where old leaves have fallen. At the very top, inside the crown, is a single **growing point** (the terminal bud or *palm heart*), which produces every new leaf and flower cluster.

### Characteristics
- Because the coconut is a monocot, the trunk has no cambium (the layer that adds a new ring of wood each year in broad-leaved trees). The trunk gets its width early in the life of the palm and afterwards mainly grows in height.
- The trunk is made of tough fibres with softer tissue between them. It bends in strong wind without breaking easily.
- It carries water and minerals upward from the roots and food downward from the leaves.

### Why this matters
- There is **only one growing point**. If it is destroyed - by bud rot, a red palm weevil attack or injury - the palm cannot grow a new top and it dies. Protecting the crown is therefore the first rule of coconut farming.
- The trunk cannot heal a wound by growing new bark over it. Cuts, climbing steps cut into the trunk and mechanical injuries give entry to the red palm weevil and the stem bleeding fungus. ICAR-CPCRI advises avoiding trunk wounds, treating any wound with coal tar and leaving about 1.2 m of the leaf stalk when cutting leaves.

### Tall vs dwarf trunks
| Feature | Tall varieties | Dwarf varieties |
| Height | About 15-18 m | About 5-7 m |
| Trunk base | Swollen bole, thicker trunk | Slimmer trunk, smaller bole |
| Life span | About 80-90 years | About 40-50 years |"""),


("Leaves (fronds) - the food factory",
"""### Structure
The coconut leaf is a large **pinnate (feather-shaped)** leaf called a frond. A strong, thick **petiole** (leaf stalk) is attached to the trunk and carries a long central rib (**rachis**) with many narrow leaflets on both sides. The fronds form the crown at the top of the trunk.

### Functions
- **Photosynthesis:** leaves capture sunlight and make sugars from carbon dioxide and water. Coconut uses the C3 pathway of photosynthesis (FAO), which is why it needs plenty of sunlight and does not grow well in shade or cloudy conditions (TNAU).
- **Transpiration:** leaves release water vapour, which draws water up from the roots and cools the palm.
- **Protection:** the leaf bases and petioles protect the growing point and the young flower clusters.

### The spindle leaf
In the middle of the crown stands the youngest, still-folded leaf, called the **spindle leaf** (or spear leaf). It opens roughly once a month in a healthy palm. The spindle leaf is the first place where bud rot, leaf rot and many pests attack. Farmers watch it closely: a spear that turns pale, breaks or fails to open is an early warning sign.

### Practical points
- Each new leaf produces a flower cluster in its leaf axil (the angle between leaf and trunk). A palm with many healthy leaves therefore produces more bunches.
- TNAU advises that **green leaves should not be cut** while harvesting, because this reduces yield. Cut only dry, dead leaves.
- Leaf colour is a useful indicator of the nutrition status of the palm; yellowing, bronzing or small leaves can point to deficiencies (see Cultivation Guide, chapter 06)."""),


("Inflorescence and flowers - how nuts begin",
"""### The inflorescence
A coconut flower cluster (inflorescence) emerges from the axil of a leaf. At first it is enclosed in a hard, boat-shaped sheath called the **spathe**. When the spathe splits open, it reveals a central axis (the **spadix**) with many branches (spikelets).

### Male and female flowers
- Along each spikelet there are **many small male flowers**.
- At the base of the spikelets there are **a few larger female flowers**. Only female flowers can become coconuts.
- In **tall varieties** the male flowers usually open first and the female flowers become receptive later, so pollen mostly comes from another palm (cross-pollination). In **dwarf varieties** the male and female phases overlap, so self-pollination is common. This is one reason why dwarfs and talls behave differently, and why hybrids are produced by controlled crossing.
- Pollination takes place by wind and by insects such as bees.

### From flower to nut
After pollination a female flower grows into a small young nut called a **button**. Many buttons fall off naturally, but severe drought, nutrient shortage and some pests increase **button shedding**. TNAU recommends husk burial and mulching to overcome drought-related button shedding.

A normal bearing palm produces about one harvestable bunch every month, roughly **14 bunches a year in tall and 16 in dwarf varieties**, and each bunch carries **5 to 15 nuts** (Tetra Pak Coconut Handbook).

### Sap (neera)
The unopened flower cluster of the palm can be gently tapped to collect a sweet sap called **neera**. The Coconut Development Board describes neera as the sap from immature, unopened flower buds. It can be filtered, pasteurised and turned into jaggery, palm sugar and syrup (see *Coconut Benefits and Uses*).

!warn: Tapping for neera should be done only by trained tappers following official guidelines, because careless tapping can damage the palm."""),


("The coconut fruit - structure",
"""[[fig:coconut-fruit|Figure 2. A coconut cut in half, with the layers from the outside to the centre, and the share of each part in a whole nut.]]

### The layers of a coconut
A coconut has the following parts, from outside to inside:

1. **Exocarp** - the thin, smooth outer skin, green when young and turning brown when the nut is old.
2. **Mesocarp (husk)** - the thick fibrous layer. This is the source of coir fibre and coir pith.
3. **Endocarp (shell)** - the hard, dark brown stony layer. It has **three "eyes"** (germination pores). The embryo lies under one of them, and the shoot of the new palm comes out through this eye.
4. **Kernel (solid endosperm)** - the white, edible coconut "meat". It is the source of copra, coconut oil, milk and desiccated coconut.
5. **Coconut water (liquid endosperm)** - the liquid in the centre of the nut.
6. **Embryo** - the tiny living part which grows into the new palm.

### Share of each part in a whole nut (TNAU)
| Part | Approximate share of whole nut |
| Husk | 50% |
| Meat (kernel) | 25% |
| Shell | 15% |
| Water | 10% |

!fact: Half the weight of a whole coconut is husk. That is why husk and coir products are so important for the coconut industry and why farmers should not waste the husk."""),


("Fruit development and maturity",
"""A coconut takes about **12 months from fertilisation to full maturity** (TNAU). During this time the nut changes in size, in the amount of water, in sugar and mineral content, and in the thickness and oil content of the kernel. The stage at which the nut is harvested decides what it can be used for.

| Age of nut (months after flower opening) | What is happening | Typical use |
| About 5-6 | Nut is nearly full of water; the kernel has barely formed (oil only about 2.7-6.2% of fresh meat in the cultivars tested) | Very young nut - rarely harvested |
| 7-9 | Water is sweet; the kernel is thin and soft. In a tall variety tested, kernel weight rose from about 20 g at 7 months to about 180 g at 9 months | **Tender coconut** (7-8 months in TNAU, 7-9 months in the Tetra Pak handbook) |
| About 11 | Husk fibre is at its best | Good-quality **coir** fibre (TNAU) |
| About 12 (range 10-13) | Kernel is thick and firm; oil content of fresh meat about 33-43% in the cultivars tested | **Mature nut**: copra, oil, milk, culinary use and **seed nuts** |

!tip: Always note the date a bunch opened or the date the bunch was last harvested. Counting months from flower opening is the most reliable way to know the maturity stage."""),


("Growth stages and life cycle of the coconut palm",
"""[[fig:life-cycle|Figure 3. Life cycle of the coconut palm, from the seed nut to the long productive phase.]]

### Stages in detail
| Stage | Approximate time | What happens |
| 1. Seed nut | Nuts harvested about 12 months after fertilisation, February to August (TNAU) | A ripe nut from a high-yielding mother palm; cured before sowing |
| 2. Germination | Sprouting after about 6-8 weeks in the nursery | The shoot emerges through an eye of the shell. Seedlings that sprout early (before about 5 months) are kept |
| 3. Nursery seedling | 9-12 months after sowing | Seedling should have at least 6 leaves and a collar girth of at least 10 cm before it is planted |
| 4. Juvenile (vegetative) phase | Years 1 to about 3-5 after field planting | The palm builds its base and leaves; no nuts yet. Manuring is increased gradually each year |
| 5. First flowering | Dwarfs: about 3.5-4.5 years; others: about 5-7 years (FAO). TNAU gives 43-63 months depending on variety | First flower clusters appear and the palm starts bearing |
| 6. Full bearing | About 10-12 years after planting (FAO) | Stable high yield |
| 7. Long productive life | Cultivated life about 50-70 years (FAO); talls about 80-90 years, dwarfs about 40-50 (TNAU) | Continuous bearing if well managed, then yield slowly declines |

### What this means for a farmer
- Coconut is a long-term investment. Early mistakes (poor seedlings, wrong spacing, poor drainage) stay with the palm for decades.
- Dwarfs and hybrids begin to bear earlier than tall varieties; talls last longer.
- Good care in the first five years decides the yield for the next fifty."""),


("Quick facts and common questions",
"""### Key facts
- Scientific name: *Cocos nucifera* L., family Arecaceae.
- One unbranched trunk and **one growing point**.
- Fibrous roots, spreading 10 m or more.
- About 12 months from flower to mature nut.
- About 5-15 nuts per bunch; roughly a bunch every month.
- Whole nut: husk 50%, meat 25%, shell 15%, water 10% (TNAU).

Q: Why does a palm die if the top of the trunk is damaged?
A: The coconut palm has only one growing point, at the top of the trunk. It makes every new leaf and flower. If it is destroyed by rot, pests or injury, there is no second bud to take over.

Q: Can a coconut palm be grown from a cutting or a branch?
A: No. The palm has no branches. Coconut is multiplied by seed nuts, so choosing a good mother palm and a good nursery is very important.

Q: Why are coconut roots spread out instead of going deep?
A: The coconut is a monocot and makes a fibrous root system. Many roots grow from the base of the trunk and spread sideways. That is why manure and water are given in a ring around the palm.

Q: What is the "button" in a coconut bunch?
A: A button is a very young nut. Some buttons shed naturally, but drought, poor nutrition and pests can cause a large loss.""")
    ],
),

# =====================================================================
# 2. COCONUT VARIETIES
# =====================================================================
dict(
    slug="varieties",
    icon="🥥",
    title="Coconut Varieties",
    card_text="Discover tall, dwarf and hybrid coconut varieties.",
    tagline="How to understand tall, dwarf and hybrid coconuts, and which improved varieties suit Karnataka and other regions of India.",
    sources=[NIRAL, CPCRI_VAR, TNAU_VAR, TNAU_HARVEST, TNAU_SEASON],
    parts=[

("Why the choice of variety matters",
"""Choosing the variety is the first and most important decision in coconut farming, because a palm stays in the field for decades. The right variety can give early income, higher yield and tolerance to local problems such as drought or disease. The wrong variety cannot be corrected later without replanting.

A good choice depends on four questions:

1. **What will you sell?** Tender nuts, mature nuts, copra, oil, or neera.
2. **How much water can you give?** Some varieties and hybrids need regular irrigation.
3. **Which problems are common in your area?** Drought, root (wilt) disease, eriophyid mite and so on.
4. **How soon do you need income?** Dwarfs and hybrids bear earlier than tall palms.

Coconut varieties in India are grouped into three types - **Tall**, **Dwarf** and **Hybrid** - and each type has many named varieties released by the ICAR-Central Plantation Crops Research Institute (ICAR-CPCRI) and by state agricultural universities."""),


("Tall, Dwarf and Hybrid - comparison",
"""[[fig:variety-compare|Figure 4. Typical height and nut yield of the three coconut groups (TNAU).]]

| Feature | Tall | Dwarf | Hybrid (Tall x Dwarf) |
| Height | About 15-18 m | About 5-7 m | Intermediate; taller than dwarfs |
| Life span | About 80-90 years | About 40-50 years | Long-term data are less complete than for tall varieties |
| Start of flowering | Later (TNAU: bearing about 8-10 years; FAO: 5-7 years) | Early - as early as the 3rd year (TNAU); 3.5-4.5 years (FAO) | Early (for example, one released hybrid bears by about the 4th year - ICAR-CPCRI) |
| Nuts per palm per year (TNAU) | 80-100 | 70-80 | 100-130 |
| Main use | Copra, oil, culinary nuts | Tender coconut water | Copra and oil; some are dual-purpose |
| Climbing / harvesting | Difficult - tall trunk | Easy - short trunk | Moderate |
| Management needed | Hardy, adaptable | Needs good water and nutrition | Needs good water and nutrition; sensitive to drought |
| Seed for planting | Collected from selected mother palms | Collected from selected mother palms | Produced only by controlled crossing; seed from hybrid palms should not be used |

!fact: Yields are averages from research stations. Your own yield depends on soil, water, manuring, pest control and the age of the palm. Under good management, released hybrids and improved varieties perform above these averages (see the tables below).

### Advantages and limitations

| Type | Advantages | Limitations |
| Tall | Long life; adaptable; widely grown; good copra and oil; good husk for coir; more tolerant of tough conditions | Late bearing; high trunk makes harvest and spraying difficult and costly |
| Dwarf | Early bearing; easy harvest and plant protection; sweet water - ideal for tender coconut | Short life; needs good water and nutrition; sensitive to copper fungicides; some dwarfs (for example Kalpasree) are sensitive to red palm weevil |
| Hybrid | Early bearing and higher nut yield; good copra per palm | Needs regular irrigation and manuring (for example, Chandrasankara is drought susceptible); seed must be produced by controlled crossing, so buy from a reliable source |"""),


("Tall varieties",
"""Tall palms are the traditional coconut of India and give most of the country's copra and oil. They grow slowly, flower later, and are very long-lived.

### Traditional tall varieties (TNAU)
- **West Coast Tall (WCT)** - suitable for Tamil Nadu, Kerala and **Karnataka**.
- **East Coast Tall (ECT)** - suitable for Tamil Nadu.
- **Tiptur Tall (TPT)** - suitable for **Karnataka**. Tiptur is a famous coconut and copra-growing area of Karnataka.

TNAU states that about 6,000 nuts of tall varieties are needed to make one tonne of copra.

### Improved tall varieties released by ICAR-CPCRI (selections)
| Variety | Source / parentage | Yield and quality | Special features | Recommended states |
| **Kalpatharu** | Selected from Tiptur Tall | 117 nuts/palm/year; copra 172 g/nut; oil 67.2% | Ball copra; drought tolerant | **Karnataka**, Tamil Nadu, Kerala |
| **Chandra Kalpa** | Selected from Lakshadweep Ordinary Tall | 100 nuts/palm/year; copra 176 g/nut; oil 72% | Ball copra; drought tolerant; high lauric acid oil | Kerala, **Karnataka**, Andhra Pradesh, Tamil Nadu, Maharashtra |
| **Kera Chandra** | Selected from Philippines Ordinary Tall | 110 nuts/palm/year; copra 198 g/nut; oil 66% | Large green fruits; oil suited to the soap industry; not for ball copra | Kerala, **Karnataka**, Konkan, Andhra Pradesh, West Bengal |
| **Kera Keralam** | Selected from West Coast Tall | 80 nuts/palm/year (rainfed); copra 176 g/nut; oil 68% | Preferred for edible oil and soap; good husk for coir | **Karnataka**, Tamil Nadu, Andhra Pradesh, Maharashtra, Kerala |
| **Kalpa Shatabdi** | Selected from San Ramon Tall | Copra 272.9 g/nut; oil 64%; about 5.01 t copra/ha/year | Dual purpose; about 612 ml tender nut water; not for ball copra | Kerala, **Karnataka**, Tamil Nadu |
| **Kalpa Haritha** | Derived from Kulasekharam Green Dwarf | 118 nuts/palm/year; copra 216 g/nut; oil 66.5% | Dual purpose; relatively tolerant to eriophyid mite | Kerala, **Karnataka** |
| **Kalpa Pratibha** | Selected from Cochin China Tall | 98 nuts/palm/year; copra 256.37 g/nut; oil 67% | Dual purpose (copra and tender nut); drought tolerant | Kerala, Andhra Pradesh, Tamil Nadu, Maharashtra |
| **Kalpa Mitra** | Selected from Java Tall | Copra 241.14 g/nut; oil 66.5% | Drought tolerant | Kerala, West Bengal |
| **Kalpa Dhenu** | Selected from Andaman Giant Tall | Copra 256.37 g/nut; oil 65.5% | Drought tolerant | Kerala, Tamil Nadu, Andaman and Nicobar |

!tip: **Ball copra** is a premium form of copra in which the whole kernel dries and separates from the shell as a ball. Varieties marked "ball copra" (Kalpatharu, Chandra Kalpa) are useful where ball copra is in demand.

Source for the table: Niral et al. (2019), ICAR. Yields are research-station figures."""),


("Dwarf varieties",
"""Dwarf palms are short, bear early and are mainly grown for **tender coconut water**. They are easier to harvest and protect because the crown is within reach of ladders and poles.

### Important dwarf varieties
| Variety | Source | Yield and quality | Special features | Recommended areas |
| **Chowghat Orange Dwarf (COD)** | Selected from indigenous orange dwarf | 112 nuts/palm/year (irrigated); copra 128 g/nut; oil 66% | Tender nut variety with high sugar content; a parent of the hybrids Chandrasankara and Kerasankara | All coconut-growing regions (tender nut) |
| **Chowghat Green Dwarf (CGD)** | Indigenous green dwarf | - | Suitable for Tamil Nadu and Kerala (TNAU) | Tamil Nadu, Kerala |
| **Kalpa Jyothi** | Derived from a Malaysian dwarf introduced in 1961 | 114 nuts/palm/year; copra 142.42 g/nut; oil 61.5% | Yellow fruits; tender nut variety | Kerala, **Karnataka**, Assam |
| **Kalpa Surya** | Derived from Malayan Orange Dwarf | 123 nuts/palm/year (irrigated) | Orange fruits; tender nut variety | Kerala, **Karnataka**, Tamil Nadu |
| **Kalpasree** | Selected from Chowghat Green Dwarf | About 18,360 nuts/ha/year | Resistant to root (wilt) disease; sensitive to pests such as red palm weevil | Root (wilt) affected tracts |

### Remember
- Dwarfs usually need regular irrigation and balanced manuring to perform well.
- Dwarf palms are sensitive to copper. For bud rot prevention in dwarfs, TNAU advises tying a small sachet containing 2 g of mancozeb in the top leaf axil instead of spraying copper on the crown.
- Because the palm is short, spraying and harvesting are safer and cheaper than for tall palms."""),


("Hybrid varieties",
"""A **hybrid** is made by crossing a tall palm with a dwarf palm by hand pollination in a seed garden. The aim is to combine the **early flowering and high nut number** of the dwarf with the **strength and large nut/copra size** of the tall.

### How hybrids behave
- Early bearing and higher nut yield per palm.
- High copra yield per hectare, if well irrigated and manured.
- Some hybrids are drought tolerant, others need summer irrigation.
- Hybrid seed nuts must come only from the official hybridisation programme. Nuts collected from hybrid palms will give mixed, uneven seedlings.

### Hybrids released for commercial cultivation (selection)
| Hybrid | Parentage | Nuts/ha/year | Copra (t/ha/year) | Special features | Recommended areas |
| **Chandra Sankara** | COD x West Coast Tall | 20,532 | 4.27 | High yield | Kerala, **Karnataka**, Tamil Nadu |
| **Kera Sankara** | West Coast Tall x COD | 19,116 | 3.78 | High yield; drought tolerant | Kerala, **Karnataka**, Maharashtra, Andhra Pradesh |
| **Chandra Laksha** | Lakshadweep Ordinary x COD | 19,293 | 3.76 | High yield; drought tolerant | Kerala, **Karnataka** |
| **Kalpa Ganga** | Gangabondam x Fiji Tall | 21,417 | 3.38 | High yield; suitable for ball copra | **Karnataka** |
| **Vasista Ganga** | Gangabondam x Philippines Ordinary | 22,125 | 3.88 | High yield | Andhra Pradesh, **Karnataka** |
| **Kalpa Sreshta** | Malayan Yellow Dwarf x Tiptur Tall | 29,227 | 6.28 | High yield; dual purpose for copra and tender nut | Kerala, **Karnataka** |
| **Kalpa Samrudhi** | Malayan Yellow Dwarf x West Coast Tall | 20,744 | 4.35 | Dual purpose; drought tolerant; higher nutrient use efficiency | Kerala, Assam |
| **Kalpa Sankara** | Chowghat Green Dwarf x West Coast Tall | 14,868 | 3.20 | Tolerant to root (wilt) disease | Root (wilt) areas |

Other hybrids, such as Laksha Ganga, Ananda Ganga, Kera Ganga, Kera Sree, Kera Sowbhagya, VHC-1, VHC-2, VHC-3, VPM-5, Godavari Ganga and the Konkan Bhatye hybrid, are recommended for Kerala, Tamil Nadu, Andhra Pradesh and Maharashtra.

ICAR-CPCRI also records that **Chandrasankara** was released in 1985, with an average of about 116 nuts per palm per year and 160-230 g of copra per nut, and that it is drought susceptible and therefore needs summer irrigation.

Source: Niral et al. (2019) and ICAR-CPCRI. Figures are research-station yields per hectare; farm yields vary."""),


("Varieties suited to Karnataka",
"""Karnataka is one of the major coconut states of India. Its coconut belt includes the Tiptur and Arsikere area in the dry interior (a traditional centre of copra production), the coastal districts, and the Malnad regions. Different regions need different choices.

### Official recommendations that include Karnataka (ICAR, Niral et al. 2019)
| Purpose | Varieties recommended for Karnataka |
| Copra and oil (tall) | Kalpatharu, Chandra Kalpa, Kera Chandra, Kera Keralam, Kalpa Shatabdi, Kalpa Haritha |
| Tender coconut (dwarf) | Kalpa Jyothi, Kalpa Surya, Chowghat Orange Dwarf |
| High yield (hybrids) | Chandra Sankara, Kera Sankara, Chandra Laksha, Kalpa Ganga, Vasista Ganga, Kalpa Sreshta |
| Ball copra | Kalpatharu, Chandra Kalpa, Kalpa Ganga |
| Drought-prone areas | Kalpatharu, Chandra Kalpa, Kera Sankara, Chandra Laksha |
| Tolerance to eriophyid mite (relative) | Kalpa Haritha |

Other points for Karnataka (TNAU):
- The recommended planting season is **May-June**.
- Commercial cultivation is practised within about 23 degrees north and south of the equator, usually below 600 m altitude.
- Monthly mean relative humidity should not fall below about 60%.
- West Coast Tall and Tiptur Tall are the traditional tall varieties for the state.

!warn: Varieties are recommended for **regions**, not for every farm. Always check with your nearest Krishi Vigyan Kendra (KVK), the Department of Horticulture or ICAR-CPCRI which variety is currently available and recommended for your taluk."""),


("Important coconut varieties of India - quick view",
"""| Region | Traditional / popular varieties | Examples of improved varieties |
| Kerala | West Coast Tall, Chowghat Orange Dwarf, Chowghat Green Dwarf | Kalparaksha, Kalpasree (root wilt), Kalpa Sankara, Kera Sankara, Chandra Sankara |
| Karnataka | West Coast Tall, Tiptur Tall | Kalpatharu, Chandra Kalpa, Kalpa Sreshta, Kalpa Ganga |
| Tamil Nadu | East Coast Tall, West Coast Tall, Chowghat dwarfs | Chandra Sankara, VHC-1, VHC-2, VHC-3, VPM-5 |
| Andhra Pradesh | East Coast Tall, Gangabondam | Godavari Ganga, Vasista Ganga |
| Maharashtra and Konkan | West Coast Tall | Kera Keralam, Konkan Bhatye Coconut Hybrid 1 |
| Island regions | Lakshadweep Ordinary, Andaman types | Chandra Kalpa, Kalpa Dhenu |

TNAU lists 11 hybrids in all, including Kerasankara, Chandrasankara and VHC 1. The ICAR-CPCRI list is longer and is being updated regularly as new varieties are released."""),


("How to choose a variety - decision guide",
"""| If your main aim is... | Think about... | Why |
| Tender coconut sales | Dwarfs such as Chowghat Orange Dwarf, Kalpa Jyothi, Kalpa Surya, or dual-purpose Kalpa Sreshta | Sweet water; easy harvest; early bearing |
| Copra and oil | Tall varieties such as Kalpatharu, Chandra Kalpa, Kera Keralam or high-yield hybrids | High oil content; larger copra per nut |
| Ball copra | Kalpatharu, Chandra Kalpa, Kalpa Ganga | Suited to ball copra |
| Early income with irrigation available | Hybrids such as Chandra Sankara, Kera Sankara, Kalpa Sreshta | Bear early and give high yield |
| Rainfed or dry conditions | Drought-tolerant selections such as Kalpatharu, Chandra Kalpa, Kera Sankara | Better suited to dry spells |
| Areas with root (wilt) disease | Kalpasree, Kalparaksha, Kalpa Sankara | Resistant or tolerant |

### Common mistakes to avoid
- Planting a hybrid without arranging regular irrigation.
- Collecting seed nuts from a hybrid palm in the belief that the offspring will be hybrids too.
- Buying seedlings from unknown sellers without a nursery label or certificate.
- Planting a tender-nut dwarf for copra, or a tall for tender nuts.
- Choosing a variety only because a neighbour grows it, without checking the local recommendation.

### Buying good planting material
Buy only from a nursery run by ICAR-CPCRI, the state Department of Horticulture, the Coconut Development Board, an agricultural university, or a certified private nursery. Ask for the name of the variety and the nursery record. See the Cultivation Guide, chapter 03, for how to judge a healthy seedling.""")
    ],
),

# =====================================================================
# 3. COCONUT BENEFITS AND USES
# =====================================================================
dict(
    slug="benefits-uses",
    icon="🌿",
    title="Coconut Benefits and Uses",
    card_text="Understand coconut products, nutrition and uses.",
    tagline="What a coconut contains, what can be made from every part of the palm, and the business opportunities in value addition.",
    sources=[TETRA_WATER, TETRA_COMP, CDB, TNAU_PROC, TNAU_VAR],
    parts=[

("Why coconut is called the Kalpavriksha",
"""Every part of the coconut palm has a use. The nut gives water, kernel and oil; the flower cluster gives sap; the husk gives fibre; the shell gives charcoal; the leaves give thatch and brooms; the trunk gives timber. A farmer can earn from the palm in many ways, and almost nothing has to be wasted.

[[fig:uses-map|Figure 5. Products and uses from the different parts of the coconut palm.]]

On a whole-nut basis (TNAU), husk is about 50%, meat 25%, shell 15% and water 10%. India produces about 6,000 million nuts a year, is the third-largest producer in the world and contributes about 18% of world output (TNAU figures, which may be older than the current year)."""),


("Nutritional composition of coconut water",
"""Coconut water is the clear liquid inside the nut. It changes with the age of the nut. The table below, from the Tetra Pak Coconut Handbook, shows how the sugars and minerals change as the nut matures.

| Component (per 100 ml unless stated) | 5-6 months | 8-9 months | 12 months or more |
| Fructose (mg/ml) | 39.04 | 32.52 | 21.48 |
| Glucose (mg/ml) | 35.43 | 29.96 | 19.06 |
| Sucrose (mg/ml) | 0.85 | 6.36 | 14.37 |
| Potassium (mg) | 220.94 | 274.32 | 351.10 |
| Sodium (mg) | 7.61 | 5.60 | 36.51 |
| Magnesium (mg) | 22.03 | 20.87 | 31.65 |
| Calcium (mg) | 8.75 | 15.19 | 23.98 |
| pH | 4.78 | 5.34 | 5.71 |
| Water volume per nut (ml) | 684 | 518 | 332 |

### What the table shows
- Young nuts have the most water and mainly the sugars glucose and fructose.
- As the nut matures, sucrose rises, glucose and fructose fall, and the amount of water decreases.
- **Potassium** is the main mineral and rises with maturity.

Other values reported by Indian sources: a nut of the Chowghat Orange Dwarf gives about 350 ml of tender water, with potassium about 2000 ppm and sodium about 20 ppm (TNAU). The Coconut Development Board describes tender coconut water as sterile, nutritious and thirst-quenching, rich in potassium and giving about 17.4 calories per 100 g.

!fact: Figures differ between varieties, soils and sampling methods. These tables show typical ranges, not a fixed value for every nut."""),


("Nutritional composition of the kernel",
"""The white kernel contains oil, protein, carbohydrate and fibre. Its composition changes greatly when it is dried to copra.

| Component (% of weight) | Fresh (wet) white kernel | Dry white kernel (copra) |
| Moisture | 43.5 | 3.8 |
| Oil (fat) | 38.8 | 63.6 |
| Protein | 6.2 | 8.1 |
| Carbohydrates | 10.6 | 22.4 |
| Crude fibre | 11.7 | 6.6 |
| Ash (minerals) | 0.9 | 2.1 |

Source: Tetra Pak Coconut Handbook (based on Appaiah et al., 2014). TNAU gives a similar picture: fresh kernel with 40-50% moisture and about 35% fat, and copra with 6-7% moisture and 62-65% fat.

### Coconut oil fatty acids
- The oil is rich in **saturated fatty acids**. In the sample analysed (oil from fresh white kernel) about 92.7% of fatty acids were saturated, 5.5% monounsaturated and 2.0% polyunsaturated.
- **Lauric acid** was the main fatty acid at 52.8%, followed by myristic acid (19.2%). Virgin coconut oil is reported to have 47-52% lauric acid (TNAU).

### Minerals in the kernel
The kernel contains potassium (about 1,900-2,700 mg per kg in the dwarf cultivars analysed), chloride, phosphorus, magnesium, calcium and sodium."""),


("Health and nutritional notes",
"""This section explains nutrition in simple, cautious terms. It is general information and **not medical advice**.

- **Tender coconut water** is a natural source of potassium and some other minerals, and is low in calories compared with sweetened drinks (about 17.4 calories per 100 g, Coconut Development Board). It is commonly used as a refreshing drink in hot weather.
- **The kernel** provides energy from fat and carbohydrate, plus dietary fibre and some protein.
- **Coconut oil** is rich in saturated fat (above). Like all cooking oils, it should be used in moderate amounts as part of a balanced diet. People with heart conditions, diabetes, kidney problems or special diets should follow the advice of their doctor or dietitian.
- Products such as coconut jaggery and palm sugar are sources of sugar and should be used sparingly. The Coconut Development Board reports a lower glycaemic index for coconut flower syrup (about 35); this does not make it a medicine.

!warn: Do not use coconut products as a substitute for medical treatment. Avoid health claims when selling products unless they are permitted under food regulations such as those of FSSAI."""),


("Coconut oil, copra and virgin coconut oil",
"""### Copra
**Copra** is dried coconut kernel, and the main raw material for coconut oil. Good copra has low moisture so that moulds (such as the aflatoxin-producing *Aspergillus flavus*) cannot grow. See the Cultivation Guide, chapter 08, for drying and grading.

| Type of copra | Use |
| Milling copra | Crushed in mills to extract oil (about 62-68% fat) |
| Edible copra | Eaten as a dry fruit |
| Ball copra | Premium copra made from fully mature nuts; sold at a higher price |

### Coconut oil from copra (traditional method)
1. Copra is dried and, in the traditional process, smoked and sun-dried for several days.
2. It is cooked for about 30 minutes.
3. The oil is expelled using a ghani/expeller and then filtered.

TNAU also describes a **mechanical method**: fresh meat is cooked for about 90 minutes and expelled at around 70 degrees C.

### Virgin coconut oil (VCO)
VCO is obtained from coconut milk or fresh kernel **without chemical refining**. The Coconut Development Board says its low free fatty acid content gives it a longer shelf life. TNAU quotes specifications such as moisture up to 0.25%, acid value up to 0.50 and unsaponifiable matter up to 0.8%. Refined coconut oil is used for cooking, deep frying and in industry."""),


("Coconut milk, cream, flour, desiccated coconut and other kernel products",
"""| Product | What it is | Key facts (CDB / TNAU) |
| **Coconut milk** | Oil-protein-water emulsion obtained by squeezing grated kernel | Indonesia is described as the leading exporter |
| **Coconut cream** | Rich, partially separated milk | Ready-to-use product |
| **Coconut skimmed milk** | Protein-rich watery part left after the cream is separated | Used for milk substitutes |
| **Spray-dried coconut milk powder** | Dried milk that is reconstituted with water | Spray drying is described as the best way to preserve coconut milk (fat 50-60% of total solids; dried at about 180 degrees C) |
| **Desiccated coconut (DC)** | Grated or shredded and dehydrated kernel | About 68-72% oil; dried to a very low moisture; graded as extra fine, macaroon (fine), medium and coarse; used by confectionery and food industries |
| **Coconut flour** | Made from the residue ("sapal") left after milk extraction | Uses a by-product that would otherwise be wasted |
| **Coconut chips** | Ready-to-eat snack | Made from nuts 9-10 months old; salted or sweetened |
| **Coconut biscuits, candy, chocolate, burfi** | Food items made with coconut | Biscuits and chocolate have about 3 months shelf life |

### Coconut water products
- **Coconut vinegar** - from fermented coconut water or sap.
- **Coconut squash** - concentrate of coconut water, sugar, lemon and ginger; about 3 months shelf life at ambient temperature.
- **Nata-de-coco** - a jelly-like dessert formed by bacteria on sugar-enriched coconut water."""),


("Sap (neera) products",
"""**Neera** is the sweet, unfermented sap collected from immature, unopened flower buds. It is filtered and pasteurised. Left alone it ferments quickly, so it must be handled with care.

| Product | How it is made | Key facts |
| **Neera (beverage)** | Filtered, pasteurised and kept cool | Can be canned for up to 2 months at room temperature (CDB) |
| **Coconut jaggery (gur)** | Neera boiled to about 118-120 degrees C and allowed to solidify | TNAU quotes a jaggery yield of 12-15% from sweet toddy |
| **Coconut palm sugar** | Crystallised from palm jaggery | CDB gives a 15% recovery and low glycaemic index |
| **Coconut flower syrup** | Neera concentrated into syrup | About 50% sucrose; glycaemic index about 35 (CDB) |
| **Treacle, vinegar, arrack** | Boiling down, fermenting or distilling | Fermented products are regulated - only licensed units may produce alcohol |

!tip: Neera tapping provides year-round income because the palm gives sap throughout the year. In many areas, groups of farmers have formed producer organisations for tapping, processing and marketing. Check current Coconut Development Board and state excise rules before starting."""),


("Uses of husk, shell, leaves, trunk and other by-products",
"""| Part | Products | Details |
| **Husk** | Coir fibre, coir pith, mats, ropes, brushes, geotextiles, mattresses | Husk is about 30% fibre and 70% coir pith (dust). Fibre from nuts about 11 months old is of good quality (TNAU) |
| **Coir pith** | Compost, mulch, growing medium, fuel briquettes | Can be composted with urea and *Pleurotus* mushroom spawn (TNAU); used as manure, mulch and briquettes |
| **Shell** | Shell powder, shell charcoal, activated carbon, handicrafts, ladles, buttons | Shell is about 34% cellulose, 36% lignin, 29% pentosans and 1% ash. Charcoal is made by burning with limited air. Steam activation at 900-1100 degrees C gives activated carbon for water treatment, solvent recovery and deodorising |
| **Leaves** | Thatch, baskets, mats, brooms, mulch, compost | Leaf stalks and bunch waste have been used to grow oyster mushrooms (590 g and 570 g per kg dry weight over 73 and 60 days, TNAU) |
| **Leaf midrib (ekel)** | Brooms | A well-known cottage industry |
| **Trunk (wood)** | Timber, furniture, panelling, poles, rafters | Wood of old, unproductive palms can be used for construction and furniture |
| **Spathe and bunch waste** | Fuel, compost | Can be recycled in vermicompost |
| **Coconut water (waste nuts)** | Vinegar, nata-de-coco | In copra making, water is often wasted; it can be collected |
| **Sap (neera)** | Sugar products | See above |"""),


("Industrial, commercial and household applications",
"""| Sector | Examples |
| **Household** | Cooking oil, grated coconut, milk for curries and sweets, tender coconut drink, coconut chutney, coir brush and mat, shell ladle, leaf broom, fuel from husk and shell |
| **Food industry** | Refined oil, desiccated coconut, coconut milk and cream, chips, biscuits, chocolates, ready-to-drink coconut water, neera and jaggery |
| **Personal care and cosmetics** | Hair oil, soaps (oil from varieties such as Kera Chandra is preferred for soap), skin oils |
| **Industrial** | Soap and oleochemicals, activated carbon (water and air purification), coir geotextiles for slope protection, coir pith for horticulture |
| **Agriculture** | Coir pith compost, mulch, mushroom substrate, husk burial, shell charcoal |
| **Handicrafts and furniture** | Shell crafts, coconut-wood furniture, leaf mats |"""),


("Value-added products and business opportunities",
"""Value addition means converting a raw product into a product that sells at a higher price. A farmer who sells only mature nuts earns less than a farmer who processes some of the crop. Here are the options, from simple to advanced.

| Opportunity | Raw material | Typical activity | Things to plan |
| Tender coconut sales | Dwarf and hybrid nuts | Selling nuts directly or trimmed, packed nuts | Fast, regular harvest; cold handling for distant markets |
| Copra and oil | Mature nuts | Drying copra; small oil extraction unit | Good drying (low moisture); quality grading |
| **Virgin coconut oil** | Fresh kernel or milk | Small-scale unit | Hygiene; quality testing; food licence |
| Desiccated coconut / chips | Mature nuts | Small processing unit | Food safety standards; packaging |
| **Neera, jaggery and sugar** | Flower sap | Tapping and processing | Trained tappers; cold chain; licences |
| Coir and coir pith | Husk | Fibre extraction, mats, ropes, compost | Machinery; market linkages |
| Shell charcoal and handicrafts | Shell | Charcoal kilns; craft items | Market for charcoal and crafts |
| Mushroom and vermicompost | Leaf and bunch waste | Cottage unit | Training; local demand |

### Practical steps for a beginner
1. Start with one product - for example tender coconut sales or good-quality copra.
2. Visit your nearest Coconut Development Board office or KVK for training and available schemes.
3. Consider joining or forming a farmer producer organisation to share machines and negotiate prices. The Coconut Development Board promotes such societies, federations and companies.
4. Obtain food-safety registration (such as FSSAI) before selling packaged food.
5. Study price trends before selling. Kalpavriksha's Market Prices page (coming soon) is planned for this.

!warn: Check current rules, licences, and subsidy schemes with official offices before investing. Business details change over time.""")
    ],
),

# =====================================================================
# 4. AGRICULTURAL RESEARCH AND INNOVATION
# =====================================================================
dict(
    slug="research-innovation",
    icon="🔬",
    title="Agricultural Research and Innovation",
    card_text="Explore modern coconut agricultural technologies.",
    tagline="Smart irrigation, soil health, precision farming, drones, AI disease detection and climate-resilient practices - what is proven and what is still being tested.",
    sources=[CPCRI_SOIL, TNAU_CROP, TNAU_DROUGHT, SHC, DRONE, DEEPSEQ, NIRAL, TNAU_PEST, CDB],
    parts=[

("Overview - modern technologies in coconut farming",
"""Coconut farming is changing. Research institutes such as ICAR-CPCRI, agricultural universities and the Coconut Development Board have developed better varieties, water-saving irrigation, biological pest control and value-added products. At the same time, digital tools such as soil-health cards, drones and artificial intelligence are beginning to appear in plantations.

It is important to separate what is **established practice** from what is still **under research**:

| Technology | Status |
| Improved varieties and hybrids | Established - released by ICAR-CPCRI and universities |
| Drip irrigation and fertigation | Established - recommended by TNAU and ICAR-CPCRI |
| Soil testing and Soil Health Cards | Established - national government scheme |
| Biological control and IPM | Established - recommended in official pest management advice |
| Husk burial, mulching, cover crops | Established - soil and moisture conservation |
| Drone spraying in coconut | Under study - first field trials published; efficacy not yet proven |
| AI disease detection | Research stage - models reach high accuracy on datasets; field use is still developing |"""),


("Better planting material and breeding",
"""ICAR-CPCRI has released many improved **varieties and hybrids**. They are bred or selected for specific purposes:

- **Higher yield and early bearing** - hybrids such as Chandra Sankara, Kalpa Sreshta.
- **Drought tolerance** - Kalpatharu, Chandra Kalpa, Kera Sankara and others.
- **Tolerance to root (wilt) disease** - Kalpasree, Kalparaksha, Kalpa Sankara.
- **Tender nut quality** - Kalpa Jyothi, Kalpa Surya, Chowghat Orange Dwarf.
- **Ball copra** - Kalpatharu, Chandra Kalpa, Kalpa Ganga.
- **Relative tolerance to eriophyid mite** - Kalpa Haritha.

For the full details of each variety see *Coconut Varieties*. Good planting material is the cheapest and longest-lasting technology a farmer can adopt."""),


("Smart irrigation and water management",
"""Water is the biggest limit to coconut yield in many regions, especially in the dry months. Modern water management aims to give the palm exactly the water it needs.

### Drip irrigation
- Drip irrigation delivers water slowly near the roots, with a very high application efficiency. ICAR-CPCRI reports that traditional irrigation has an efficiency of about **30-50%** while drip irrigation has about **90%**.
- In sandy soil, at least **six emitters** per palm are recommended (ICAR-CPCRI).
- ICAR-CPCRI suggests drip irrigation at about **66% of open-pan evaporation**, equal to about **32-40 litres per palm per day**, starting in November when available soil moisture falls to about 50%.
- TNAU gives region-wise schedules of **15 to 80 litres per palm per day** depending on the month and water availability (see Cultivation Guide, chapter 05).

### Fertigation
Fertigation means giving fertiliser through the drip system. TNAU recommends monthly fertigation at about **75% of the recommended fertiliser dose**.

### Sensors and automation
Soil-moisture sensors, weather data and timers can switch pumps on only when the soil is dry. This saves water and electricity. These systems are available commercially, but a farmer should start with a simple, well-managed drip system and add sensors later.

!tip: Even without sensors, you can check soil moisture by digging a small hole near the basin edge and feeling the soil. Water the palm only if it is dry in the root zone."""),


("Soil health monitoring",
"""Soil health means the ability of the soil to supply water, air and nutrients to the palm. Regular monitoring prevents both under-feeding and wasteful over-feeding.

### Soil Health Card scheme
The Government of India's **Soil Health Card** gives each farm holding a report on soil status and fertiliser advice. It reports **12 parameters**: nitrogen, phosphorus, potassium, sulphur, zinc, iron, copper, manganese, boron, pH, electrical conductivity and organic carbon. A farm normally gets a card once every 3 years. Samples are taken from 15-20 cm depth at four corners and the centre of a field, mixed together, and shaded places are avoided.

### What soil data tell a coconut farmer
- ICAR-CPCRI found that coastal sandy coconut soils have pH from about 5.5 to 8.3, very low organic carbon (0-0.46%) and very low available potassium, so extra potassium is needed.
- Soils low in organic matter benefit from farmyard manure, green manure and coir pith compost.
- Soil data decide whether lime, magnesium or micronutrients are needed.

### Keeping records
Write down the date and quantity of each manure and fertiliser application, rainfall, irrigation and yield per plot. Over a few years these records show which parts of the farm are weak and why."""),


("Precision agriculture",
"""**Precision agriculture** means giving each part of a farm the water, nutrients and protection it actually needs, rather than treating the whole farm the same way. For coconut, practical forms of precision farming include:

- **Block-wise soil testing and manuring** - different plots get different doses, based on the soil report.
- **Individual palm records** - noting yield, symptoms and treatments per palm, so weak palms (for example those giving fewer than 10 nuts a year in root wilt areas) are identified and replaced.
- **Water scheduling by season and soil type** - using the drip tables for your region.
- **Mapping** - using GPS or a mobile application to mark palms and record problems.
- **Weather-based advice** - using local rainfall and temperature to time sprays and irrigation.

!fact: Precision farming is not only for large estates. A farmer with 100 palms can start by numbering the palms and keeping a simple notebook."""),


("Drone applications",
"""Spraying tall coconut palms by hand is slow, difficult and dangerous, because workers must climb or use high-pressure equipment. Drones (unmanned aerial vehicles) have therefore attracted interest.

### What research says
A 2024 study in the journal *Heliyon* tested a hexacopter drone sprayer with a 10-litre payload on tall coconut palms. It measured how well spray droplets reached the spindle, middle and lower parts of the crown at three spray heights (1, 2 and 3 m) and three hovering times (5, 8 and 11 seconds).

- The authors recommended spraying from about **2 m height with an 8-second hover**.
- Coverage close to the desired range was achieved, but some settings over-sprayed the top of the crown.

### Limits of the study
- It measured droplet deposition only; it **did not test whether pests or diseases were actually controlled**.
- It used one site, nine trees and three days of weather.
- The authors state that comparison with the usual manual spray method and checks on drift are needed before commercial adoption.

### Other drone uses
- Mapping a plantation and counting palms.
- Looking at crowns for signs of stress or disease from the air.
- Checking drainage and water-logged areas after heavy rain.

!warn: Drone operation in India is regulated. Use only trained, authorised operators, follow national drone rules, and do not spray any chemical that is not approved for coconut."""),


("AI-based pest and disease detection",
"""Artificial intelligence (AI) can learn to recognise diseases from photographs. A farmer takes a picture of a leaf, bud or trunk; a model compares it with thousands of labelled pictures and suggests what the problem may be.

[[fig:ai-flow|Figure 6. How an AI disease-detection tool works, and why expert confirmation is still needed.]]

### Example from research
**DeepSeqCoco** (2025) is a deep learning model designed to run on mobile phones. It uses a pre-trained image network (EfficientNet-B3) and was trained on a public data set of about 5,800 coconut-tree images from Maharashtra, India. It sorts the pictures into **five classes**: bud root dropping, bud rot, gray leaf spot, leaf rot and stem bleeding. The authors report accuracy up to about **99.5%** on their data.

### How to read such results
- High accuracy on a research data set does **not** guarantee the same accuracy on photos taken in different farms, lighting and phone cameras.
- A tool can suggest a likely cause, but a trained plant-protection officer should confirm the diagnosis before costly or risky treatments.
- AI can only recognise problems it was trained on. It may miss new problems or nutrient deficiencies that look similar to diseases.

### Where Kalpavriksha can use this
In a later step, the Kalpa AI assistant can answer disease questions using the knowledge in this site, help the farmer compare symptoms, and advise contacting a KVK. A photo-based disease detector is a possible future feature, but it would be presented only as decision support."""),


("Biological control and integrated pest management",
"""Integrated Pest Management (IPM) uses many methods together and chemicals only when necessary. Scientific recommendations already include several biological and mechanical tools:

| Problem | Non-chemical tool | Source |
| Rhinoceros beetle | Manure-pit sanitation; *Metarhizium anisopliae* fungus; virus-infected beetle release; pheromone traps (about 1 per 2 hectares) | TNAU, ICAR-CPCRI |
| Black-headed caterpillar | Release of the parasitoid *Goniozus nephantidis* (about 3,000 per hectare) at larval stage 2-3 | TNAU |
| Red palm weevil | Avoiding wounds; food-baited bucket traps with pheromone lures; destroying infested palms | ICAR-CPCRI |
| Eriophyid mite | Crown cleaning; neem oil-garlic spray; balanced nutrition | ICAR-CPCRI, TNAU |
| Basal stem rot | *Trichoderma viride* and *Pseudomonas fluorescens* with farmyard manure and neem cake | TNAU |

See the Cultivation Guide, chapter 07, for detailed symptoms and management."""),


("Sustainable and climate-resilient farming practices",
"""Climate change brings longer dry spells, heavy bursts of rain and more pest attacks. A resilient coconut garden saves water, builds soil and spreads risk.

### Water conservation
- **Husk burial** - TNAU advises burying about 100 husks per palm with the concave side upwards in trenches around the palm to store monsoon water and reduce button shedding. ICAR-CPCRI notes that a fully soaked husk can hold **5-6 times its weight in water**.
- **Mulching** - dried leaves, husks or coir pith around the palm reduce evaporation.
- **Drip irrigation and fertigation** - save water and fertiliser.

### Building soil health
- **Cover crops** such as cowpea and sunnhemp are grown in the basin during the rainy months and incorporated at about 50% flowering (ICAR-CPCRI).
- **Gliricidia** planted in the interspaces and pruned several times a year can supply a large part of the nitrogen need - ICAR-CPCRI estimates about 88% of the nitrogen, 27% of phosphorus and 13% of the potassium requirement of the palms from one hectare's prunings.
- **Vermicomposting** of coconut leaves and waste has been demonstrated to give about 4.2-5.6 tonnes of compost per hectare per year.

### Reducing risk
- **Intercropping** and mixed farming spread income across different crops.
- **Tolerant varieties** protect against drought and root wilt.
- **Healthy, balanced nutrition** makes palms more resistant to mites and diseases.
- **Recycling** of palm leaves and husks avoids burning and returns nutrients to the soil.

[[fig:husk-burial|Figure 7. Husk burial and mulching help the palm store monsoon water for the dry season.]]"""),


("Where Kalpavriksha fits in - digital tools for farmers",
"""This project brings several of these ideas together for farmers:

- A **Knowledge Hub and Cultivation Guide** with reliable, referenced information.
- A planned **multilingual AI assistant** (Kannada, Hindi and English) to answer farming questions.
- Planned **official market price information** so farmers can decide when to sell.
- A **Products shop** (demo) where coconut products can be browsed, added to a cart and ordered.

### Research gaps and opportunities
- Photo-based disease identification tested in real field conditions in Karnataka.
- Weather-linked irrigation advice for small farmers.
- Digital records of yield per palm and treatments.
- Local-language advice that farmers can use from a mobile phone.

!tip: These are good topics for a project report: define the problem, describe the data you would need, and explain how farmers would benefit.""")
    ],
),

]
