"""Guide articles for /guides/. Plain, factual, no invented figures (see docs/GROWTH_PLAN.md rules).

Each guide: slug, title (<title>), desc (meta description), h1, kicker, lede, photo, sections, faqs, related.
A section is (heading, [blocks]); a block is a paragraph string, or a list of strings for a bullet list.
Strings may contain simple inline HTML (links, <b>).
"""

GUIDES = [
    {
        "slug": "are-solar-panels-worth-it-north-west",
        "title": "Are Solar Panels Worth It in the North West? | One Energy NW",
        "desc": "Do solar panels pay off in Manchester, Merseyside and Cheshire? What affects the value, how the North West weather really affects output, and how to check your home.",
        "h1": "Are solar panels worth it in the North West?",
        "kicker": "Guide",
        "lede": "Short answer: for most homeowners with a suitable roof, yes. Here’s what actually decides whether solar pays off for your home, and how to find out before you spend anything.",
        "photo": ("install-blue-sky.jpg", "Solar panels on a tiled house roof under a clear blue sky", 1400, 1157),
        "sections": [
            ("Do solar panels work with North West weather?", [
                "Yes. Panels generate electricity from daylight, not just direct sunshine. Output is lower on grey days and in winter and higher through spring and summer, which is why the value of a system is always worked out over a full year rather than a single day.",
                "Germany, with a similar climate to ours, is one of the biggest users of solar in Europe. Cloud matters less than people expect; roof direction and shading usually matter more.",
            ]),
            ("What decides whether it’s worth it for you", [
                ["<b>Roof direction.</b> South-facing roofs generate the most. East and west roofs still work well and spread generation across the morning and afternoon.",
                 "<b>Shading.</b> Trees, chimneys and nearby buildings can reduce output. A proper survey checks this on your roof, not from a satellite photo.",
                 "<b>How much electricity you use, and when.</b> Every unit you use from your panels is one you don’t buy. Homes that use power during the day, or that add a battery, use more of their own electricity.",
                 "<b>Your electricity tariff.</b> The higher your unit price, the more each unit you generate is worth.",
                 "<b>Getting paid for the rest.</b> Under the <a href=\"../smart-export-guarantee-explained/\">Smart Export Guarantee</a>, energy suppliers pay you for the electricity you send back to the grid."],
            ]),
            ("Costs worth knowing about", [
                "Home solar panels and batteries currently have <a href=\"../zero-vat-on-solar-panels-and-batteries/\">0% VAT until 31 March 2027</a>. Finance options are available if you’d rather spread the cost (subject to status, terms apply).",
                "Panels have no moving parts and need very little maintenance, so running costs are low over the life of the system.",
            ]),
            ("How to find out for your home", [
                "Try our <a href=\"../../#savings\">savings calculator</a> for a quick illustration, then book a free home survey. We look at your roof, your usage and your goals and give you a clear, itemised quote, with no obligation to go ahead.",
            ]),
        ],
        "faqs": [
            ("Do solar panels still work in winter?", "Yes, but they produce less because the days are shorter and the sun is lower. Most of a system’s yearly output comes from spring and summer."),
            ("Is my roof big enough?", "Most semi-detached and detached homes have room for a worthwhile system, and smaller roofs can still work. We check the space, direction and shading during the free survey."),
            ("Should I add a battery?", "It depends on when you use electricity. See our guide: <a href=\"../is-a-solar-battery-worth-it/\">Is a solar battery worth it?</a>"),
        ],
        "related": ["is-a-solar-battery-worth-it", "zero-vat-on-solar-panels-and-batteries", "do-i-need-planning-permission-for-solar-panels"],
    },
    {
        "slug": "is-a-solar-battery-worth-it",
        "title": "Is a Solar Battery Worth It? | One Energy North West",
        "desc": "How a home solar battery works, who benefits most, how it works with cheaper overnight tariffs, and whether you can add one later.",
        "h1": "Is a solar battery worth it?",
        "kicker": "Guide",
        "lede": "A battery lets you keep the electricity your panels make during the day and use it in the evening. Whether it’s worth it depends mostly on when your household uses power.",
        "photo": ("install-home-evening.jpg", "A semi-detached home with all-black solar panels on its roof", 1400, 898),
        "sections": [
            ("What a battery does", [
                "Without a battery, any electricity your panels make that you don’t use straight away goes to the grid. With one, that surplus is stored and used later, typically in the evening when most homes use the most electricity.",
                "The result is that you use more of your own electricity and buy less from your supplier.",
            ]),
            ("Who benefits most", [
                ["Households that are out during the day and use most of their electricity in the evening.",
                 "Homes with higher electricity use, for example with an electric car, heat pump or electric cooking.",
                 "People on a time-of-use tariff, who can also charge the battery from the grid when electricity is cheaper overnight.",
                 "Anyone who wants backup-ready options to keep essentials running during a power cut (this needs a suitable system, so ask us)."],
            ]),
            ("When a battery may not be needed", [
                "If someone is at home using electricity through most of the day, you may already use much of what your panels make. A good installer will show you the figures with and without a battery so you can decide.",
            ]),
            ("Can I add a battery later?", [
                "Yes. Most existing systems can have a battery added. We check your inverter and wiring and recommend a battery that works with what you have. See <a href=\"../adding-a-battery-to-existing-solar-panels/\">adding a battery to existing solar panels</a>.",
                "Home batteries currently have <a href=\"../zero-vat-on-solar-panels-and-batteries/\">0% VAT until 31 March 2027</a>, including when added to existing panels.",
            ]),
        ],
        "faqs": [
            ("What size battery do I need?", "It’s based on how much electricity you use in the evening and overnight, and how much surplus your panels produce. We size it from your actual usage during the survey."),
            ("Can I charge the battery from the grid?", "Yes, many batteries can charge from the grid at cheaper times if you’re on a suitable tariff, as well as from your panels."),
            ("Does a battery work in a power cut?", "Only if the system is set up for backup. Backup-ready options are available; ask us when we quote."),
        ],
        "related": ["adding-a-battery-to-existing-solar-panels", "are-solar-panels-worth-it-north-west", "smart-export-guarantee-explained"],
    },
    {
        "slug": "zero-vat-on-solar-panels-and-batteries",
        "title": "0% VAT on Solar Panels and Batteries (to March 2027) | One Energy NW",
        "desc": "Home solar panels and batteries currently have 0% VAT until 31 March 2027. What it covers, who it applies to, and what to do if you’re thinking about solar.",
        "h1": "0% VAT on solar panels and batteries",
        "kicker": "Guide",
        "lede": "Solar panels and batteries installed in homes currently have 0% VAT, until 31 March 2027. Here’s what that means for you.",
        "photo": ("install-clay-tiles.jpg", "Solar panels on an orange clay-tiled roof", 1200, 702),
        "sections": [
            ("What the 0% VAT covers", [
                ["Solar panels installed on homes.",
                 "Home battery storage, whether fitted with new panels or added to an existing system.",
                 "The installation work that goes with them."],
                "The relief applies to installations in residential properties. Business installations are treated differently, so ask us if you’re quoting for commercial premises.",
            ]),
            ("Why the date matters", [
                "The 0% rate is in place until 31 March 2027. If you’re thinking about solar or a battery, it’s worth getting a quote in good time: allow for the survey, design and installation dates before that deadline.",
            ]),
            ("Other ways to manage the cost", [
                "Finance options are available so you can spread the cost with manageable monthly payments (subject to status, terms apply). Your deposit is protected through IWA insurance-backed cover.",
            ]),
        ],
        "faqs": [
            ("Does 0% VAT apply if I add a battery to panels I already have?", "Yes, home batteries qualify whether they’re installed with new panels or added to an existing system."),
            ("Do I need to claim the VAT back?", "No. When the rate applies, the installer charges 0% VAT on the invoice, so there’s nothing to claim."),
        ],
        "related": ["are-solar-panels-worth-it-north-west", "is-a-solar-battery-worth-it", "adding-a-battery-to-existing-solar-panels"],
    },
    {
        "slug": "smart-export-guarantee-explained",
        "title": "The Smart Export Guarantee (SEG) Explained | One Energy NW",
        "desc": "How the Smart Export Guarantee pays you for the solar electricity you send to the grid, what you need to qualify, and how to choose an export tariff.",
        "h1": "The Smart Export Guarantee explained",
        "kicker": "Guide",
        "lede": "The Smart Export Guarantee (SEG) means you get paid for the solar electricity you don’t use and send back to the grid.",
        "photo": ("install-large-roof.jpg", "Three arrays of solar panels across a large roof", 1200, 675),
        "sections": [
            ("How it works", [
                "When your panels make more electricity than your home is using, the extra flows to the grid. Under the SEG, larger licensed energy suppliers must offer a tariff that pays you for it, per unit exported.",
                "You don’t have to take the export tariff from the same company that supplies your electricity, so it’s worth comparing.",
            ]),
            ("What you need to qualify", [
                ["A system installed by an MCS-certified installer (One Energy North West is MCS accredited).",
                 "A meter that can record what you export, usually a smart meter.",
                 "To sign up for an export tariff with a supplier. Payments aren’t automatic until you do."],
            ]),
            ("Choosing an export tariff", [
                "Rates vary between suppliers and change over time. Some are fixed and some follow the market, and some of the better rates are only available if you also buy your electricity from that supplier. Compare a few before you sign up.",
                "Remember that using your own electricity is usually worth more than exporting it, which is why many people add a <a href=\"../is-a-solar-battery-worth-it/\">battery</a>.",
            ]),
        ],
        "faqs": [
            ("Is the SEG the same as the old Feed-in Tariff?", "No. The Feed-in Tariff closed to new applicants in 2019. The SEG is how new systems are paid for exported electricity."),
            ("Do I get SEG payments automatically?", "No, you need to apply for an export tariff with a supplier once your system is installed and registered."),
        ],
        "related": ["are-solar-panels-worth-it-north-west", "is-a-solar-battery-worth-it", "zero-vat-on-solar-panels-and-batteries"],
    },
    {
        "slug": "do-i-need-planning-permission-for-solar-panels",
        "title": "Do I Need Planning Permission for Solar Panels? | One Energy NW",
        "desc": "Most home solar panels don’t need planning permission. When you might need it (listed buildings, conservation areas, flats, flat roofs) and how we check for you.",
        "h1": "Do I need planning permission for solar panels?",
        "kicker": "Guide",
        "lede": "For most homes in England and Wales, no. Roof-mounted solar panels usually count as permitted development. There are some exceptions worth knowing about.",
        "photo": ("install-slate.jpg", "All-black solar panels on a natural slate roof", 1200, 1142),
        "sections": [
            ("When you usually don’t need permission", [
                "Panels on the roof of a house generally fall under permitted development, as long as they sit close to the roof surface, don’t stand above the highest part of the roof, and are positioned to keep their visual impact down.",
            ]),
            ("When you might need permission", [
                ["<b>Listed buildings</b>, which need listed building consent.",
                 "<b>Conservation areas</b> and protected landscapes, where panels on some roof slopes (often those facing a road) can need permission.",
                 "<b>Flats and apartments</b>, where the roof is usually shared or owned by a freeholder whose permission is needed.",
                 "<b>Flat roofs and ground-mounted systems</b>, which have their own limits.",
                 "<b>Commercial buildings</b>, which follow different rules depending on the size of the system."],
                "Your local council makes the final decision. Each of our <a href=\"../../#areas\">area pages</a> names the council for that area.",
            ]),
            ("How we handle it", [
                "We check planning as part of the free survey, before you commit to anything. We also handle notifying your electricity network operator, which every installation needs, planning or not.",
            ]),
        ],
        "faqs": [
            ("Do I need building regulations approval?", "Installations need to meet building regulations. As an accredited installer, we handle the certification for the work we carry out."),
            ("I rent my home. Can I get solar?", "You’ll need your landlord’s written permission before anything is installed."),
        ],
        "related": ["are-solar-panels-worth-it-north-west", "zero-vat-on-solar-panels-and-batteries", "adding-a-battery-to-existing-solar-panels"],
    },
    {
        "slug": "adding-a-battery-to-existing-solar-panels",
        "title": "Adding a Battery to Existing Solar Panels | One Energy North West",
        "desc": "Can you add a battery to the solar panels you already have? How it works with your existing inverter, what to check first, and how we can help.",
        "h1": "Adding a battery to existing solar panels",
        "kicker": "Guide",
        "lede": "If you already have solar panels, adding a battery is one of the simplest ways to get more from them. Most existing systems can take one.",
        "photo": ("install-red-roof.jpg", "Solar panels on a red clay-tiled house roof", 1200, 1302),
        "sections": [
            ("Why add a battery", [
                "Without a battery, the electricity your panels make while you’re out goes to the grid. A battery stores it so you can use it in the evening, which means buying less from your supplier.",
            ]),
            ("How it works with your system", [
                ["<b>Keep your existing inverter:</b> in many cases a battery can be added alongside it.",
                 "<b>Replace the inverter:</b> if yours is older or due for replacement, a hybrid inverter can run both the panels and the battery.",
                 "We check the age and type of your inverter, your wiring and your usage before recommending anything."],
            ]),
            ("Things to check first", [
                ["Is your current system working properly? A <a href=\"../../already-have-solar/\">health check</a> is a good starting point.",
                 "If you’re on the old Feed-in Tariff, we’ll check how a battery fits with your arrangement before installing.",
                 "Where the battery will go: it needs a suitable indoor or sheltered location."],
            ]),
            ("Costs", [
                "Home batteries currently have <a href=\"../zero-vat-on-solar-panels-and-batteries/\">0% VAT until 31 March 2027</a>, including when added to an existing system. Finance options are available (subject to status, terms apply).",
            ]),
        ],
        "faqs": [
            ("Will you add a battery to a system another company installed?", "Yes. We work on existing systems whoever fitted them."),
            ("How long does it take?", "Adding a battery is usually a shorter job than a full solar installation. We agree the date with you in advance."),
        ],
        "related": ["is-a-solar-battery-worth-it", "zero-vat-on-solar-panels-and-batteries", "smart-export-guarantee-explained"],
    },
]
