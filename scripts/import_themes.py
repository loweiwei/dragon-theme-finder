from app.database import SessionLocal
from app.models import MainClass, Subcategory, Theme, ThemeVariant, ThemeImage


THEMES_TO_IMPORT = [
# cmmpt/
    # classic/
        # Highlighter
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Highlighter",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "N/S"},
                {"slot": 2, "color": "Pitch", "material": "N/S"},
                {"slot": 3, "color": "N/S", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/highlighter.png",
                    "title": "Highlighter Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/highlighter_1.png",
                    "title": "Highlighter on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Oreo
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Oreo",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "N/S"},
                {"slot": 2, "color": "White", "material": "N/S"},
                {"slot": 3, "color": "Pitch", "material": "N/S"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Oreo.png",
                    "title": "Oreo Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Oreo_1.png",
                    "title": "Oreo on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # VaporWave
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "VaporWave",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "GhostBrimstone",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Depth", "material": "Neon"},
                {"slot": 2, "color": "Purple", "material": "Neon"},
                {"slot": 3, "color": "Drip", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/VaporWave.png",
                    "title": "VaporWave Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/VaporWave_1.png",
                    "title": "VaporWave on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Gargoyle
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Gargoyle",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Delta177332",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Coal", "material": "Slate"},
                {"slot": 2, "color": "Coal", "material": "Slate"},
                {"slot": 3, "color": "Coal", "material": "Slate"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Gargoyle.png",
                    "title": "Gargoyle Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Gargoyle_1.png",
                    "title": "Gargoyle on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Cracked Lava
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Cracked Lava",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Any Black/NS", "material": "CL"},
                {"slot": 2, "color": "Any Black/NS", "material": "CL"},
                {"slot": 3, "color": "Any Black/NS", "material": "CL"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Cracked Lava.png",
                    "title": "Cracked Lava Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Cracked Lava_1.png",
                    "title": "Cracked Lava on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Cracked Lava(Leg c)
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Cracked Lava(Leg c)",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Any Black/Leg c", "material": "CL"},
                {"slot": 2, "color": "Any Black/Leg c", "material": "CL"},
                {"slot": 3, "color": "Any Black/Leg c", "material": "CL"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Cracked Lava(Leg c).png",
                    "title": "Cracked Lava(Leg c) Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Cracked Lava(Leg c)_1.png",
                    "title": "Cracked Lava(Leg c) on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Reverse Highlighter
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Reverse Highlighter",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "N/S"},
                {"slot": 2, "color": "White", "material": "N/S"},
                {"slot": 3, "color": "N/S", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Reverse Highlighter.png",
                    "title": "Reverse Highlighter Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Reverse Highlighter_1.png",
                    "title": "Reverse Highlighter on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Reverse Oreo
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Reverse Oreo",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "N/S"},
                {"slot": 2, "color": "Pitch", "material": "N/S"},
                {"slot": 3, "color": "White", "material": "N/S"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Reverse Oreo.png",
                    "title": "Reverse Oreo Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Reverse Oreo_1.png",
                    "title": "Reverse Oreo on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Phantom
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Phantom",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "FF"},
                {"slot": 2, "color": "Pitch", "material": "FF"},
                {"slot": 3, "color": "Pitch", "material": "FF"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Phantom.png",
                    "title": "Phantom Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Phantom_1.png",
                    "title": "Phantom on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Ghost
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Ghost",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "FF"},
                {"slot": 2, "color": "White", "material": "FF"},
                {"slot": 3, "color": "White", "material": "FF"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Ghost.png",
                    "title": "Ghost Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Ghost_1.png",
                    "title": "Ghost on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Topiaries/Hedge/Grassman
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Topiaries/Hedge/Grassman",
            "abbreviation": None,
            "element": "Grass",
            "creator": "Delta177332, Taliven, RyeBread",
            "notes": "Theme made first in 2020, called Topiaries. Unknowingly made Hedge. Originally known as Grassman, changed due to creator's request.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Grass", "material": "Grass"},
                {"slot": 2, "color": "Grass", "material": "Grass"},
                {"slot": 3, "color": "Grass", "material": "Grass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Topiaries_Hedge_Grassman.png",
                    "title": "Topiaries/Hedge/Grassman Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Topiaries_Hedge_Grassman_1.png",
                    "title": "Topiaries/Hedge/Grassman on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Scarlet Macaw
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Scarlet Macaw",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "Lost OG theme created in early 2020, despite Meaning comes before; the Jester preset Pot (Pepper, Blue, Gold). It is possible there is 2 Macaw versions, but unconfirmed.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Tomato", "material": "Sand"},
                {"slot": 2, "color": "Smoke", "material": "Sand"},
                {"slot": 3, "color": "Marigold", "material": "Sand"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Scarlet Macaw.png",
                    "title": "Scarlet Macaw Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Scarlet Macaw_1.png",
                    "title": "Scarlet Macaw on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Emo
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Classic Themes",
            "subcategory_sort_order": 1,
            "theme_name": "Emo",
            "abbreviation": None,
            "element": "Death",
            "creator": "Mazeingmaze",
            "notes": "Mats can be changed.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Glass"},
                {"slot": 2, "color": "Night", "material": "Glass"},
                {"slot": 3, "color": "Black", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Emo.png",
                    "title": "Emo Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Emo_1.png",
                    "title": "Emo on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Dragon Adventures Mascot/
        # Rodger
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Dragon Adventures Mascot",
            "subcategory_sort_order": 2,
            "theme_name": "Rodger",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Spruce", "material": "Glass"},
                {"slot": 2, "color": "Creme", "material": "Glass"},
                {"slot": 3, "color": "Petal", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Rodger.png",
                    "title": "Rodger Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Rodger_1.png",
                    "title": "Rodger on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Solstice Event 2022/
        # Sunburnt Sammy
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Solstice Event 2022",
            "subcategory_sort_order": 3,
            "theme_name": "Sunburnt Sammy",
            "abbreviation": None,
            "element": "Fire / Firework",
            "creator": "Jeshire / Tauxik",
            "notes": "Community adored, many people had worked on bringing Sammy to the hands of players.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Carmine", "material": "Sand"},
                {"slot": 2, "color": "Banana", "material": "Sand"},
                {"slot": 3, "color": "Stone", "material": "Sand"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Sunburnt Sammy.png",
                    "title": "Sunburnt Sammy Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Sunburnt Sammy_1.png",
                    "title": "Sunburnt Sammy on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Halloween Event 2023
        # Pooki
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Halloween Event 2023",
            "subcategory_sort_order": 4,
            "theme_name": "Pooki",
            "abbreviation": None,
            "element": "Obsidian",
            "creator": "SeasonIs",
            "notes": "Thank you to Lotus and Speedy who assisted in breeding for Pooki! Beloved Pumpkin, Pooki!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Sable", "material": "Ice"},
                {"slot": 2, "color": "Pumpkin", "material": "Foil"},
                {"slot": 3, "color": "Emerald", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Pooki.png",
                    "title": "Pooki Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Pooki_1.png",
                    "title": "Pooki on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Winter Holiday Event 2023
        # Sylvester
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Winter Holiday Event 2023",
            "subcategory_sort_order": 5,
            "theme_name": "Sylvester",
            "abbreviation": None,
            "element": "Deepwood",
            "creator": "SeasonIs",
            "notes": "Thank you to Lotus for assisting with colors! Sold for the Doie's Discord Holiday Fundraiser - Raised $ Cony. Beloved Secret Sylvester (Totally not a Snowman).",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Ruby", "material": "Sand/Snow"},
                {"slot": 2, "color": "Shamrock", "material": "Ice/Snow"},
                {"slot": 3, "color": "Pearl", "material": "Foil/Snow"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Sylvester.png",
                    "title": "Sylvester Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Sylvester_1.png",
                    "title": "Sylvester on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Valentine's Event 2024
        # Collin The Card Man
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Valentine's Event 2024",
            "subcategory_sort_order": 6,
            "theme_name": "Collin The Card Man",
            "abbreviation": None,
            "element": "Vampire",
            "creator": "Lotus/Fall3n_starzzz",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pearl", "material": "Foil"},
                {"slot": 2, "color": "Abyss", "material": "Foil"},
                {"slot": 3, "color": "Slate", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Collin The Card Man.png",
                    "title": "Collin The Card Man Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Collin The Card Man_1.png",
                    "title": "Collin The Card Man on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # Hearty The Heart
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Valentine's Event 2024",
            "subcategory_sort_order": 6,
            "theme_name": "Hearty The Heart",
            "abbreviation": None,
            "element": "Vampire",
            "creator": "SeasonIs",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Abyss", "material": "Foil"},
                {"slot": 2, "color": "Cherry", "material": "Foil"},
                {"slot": 3, "color": "Pearl", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Hearty The Heart.png",
                    "title": "Hearty The Heart Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Hearty The Heart_1.png",
                    "title": "Hearty The Heart on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Galaxy Event 2024
        # Roborus
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Galaxy Event 2024",
            "subcategory_sort_order": 7,
            "theme_name": "Roborus",
            "abbreviation": None,
            "element": "Binary/Metal",
            "creator": "Lotus & SeasonIs",
            "notes": "First Galaxy event fundraiser theme!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Gravel", "material": "Glass"},
                {"slot": 2, "color": "Silver", "material": "Glass"},
                {"slot": 3, "color": "Lemon", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Roborus.png",
                    "title": "Roborus Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Roborus_1.png",
                    "title": "Roborus on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Halloween Event 2024
        # Conquest - 4 Horsemen
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Halloween Event 2024",
            "subcategory_sort_order": 8,
            "theme_name": "Conquest - 4 Horsemen",
            "abbreviation": None,
            "element": "Classic (Optional)",
            "creator": "SeasonIs - Alidam",
            "notes": "2 of 4 Horsemen themes created for D1S5's 2024 Halloween Fundraiser!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mountain", "material": "FF"},
                {"slot": 2, "color": "Lychee", "material": "N/S"},
                {"slot": 3, "color": "Denim", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Conquest - 4 Horsemen.png",
                    "title": "Conquest - 4 Horsemen Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Conquest - 4 Horsemen_1.png",
                    "title": "Conquest - 4 Horsemen on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
        # War - 4 Horsemen
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Halloween Event 2024",
            "subcategory_sort_order": 8,
            "theme_name": "War - 4 Horsemen",
            "abbreviation": None,
            "element": "Vampire (Optional)",
            "creator": "SeasonIs - Alidam",
            "notes": "1 of 4 Horsemen themes created for DTS's 2024 Halloween Fundraiser!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Blood", "material": "FF"},
                {"slot": 2, "color": "Pitch", "material": "N/S"},
                {"slot": 3, "color": "Garnet", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/War - 4 Horsemen.png",
                    "title": "War - 4 Horsemen Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/War - 4 Horsemen_1.png",
                    "title": "War - 4 Horsemen on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Winter Holiday Event 2024
        # Christmas Berry Gummy Shark
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Winter Holiday Event 2024",
            "subcategory_sort_order": 9,
            "theme_name": "Christmas Berry Gummy Shark",
            "abbreviation": None,
            "element": "Christmas",
            "creator": "SeasonIs - Alidam",
            "notes": "Foil & Christmas Material Pot recommended! (not breedable) D1S5's 2024 Holiday Fundraiser!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Blackberry", "material": "N/S"},
                {"slot": 2, "color": "Cranberry", "material": "N/S"},
                {"slot": 3, "color": "Pearl", "material": "N/S"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Christmas Berry Gummy Shark.png",
                    "title": "Christmas Berry Gummy Shark Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Christmas Berry Gummy Shark_1.png",
                    "title": "Christmas Berry Gummy Shark on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Easter Event 2025 (Sellable Easter 2026)
        # Maurice
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Easter Event 2025 (Sellable Easter 2026)",
            "subcategory_sort_order": 10,
            "theme_name": "Maurice",
            "abbreviation": None,
            "element": "Orange/Red Elements",
            "creator": "SeasonIs - Alidam",
            "notes": "Maurice the Aranga! He hoppins (Get it? hehe) to be the Aranga Default, but Shell is suspected to be close.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Abyss", "material": "Slate"},
                {"slot": 2, "color": "Silver", "material": "Sand"},
                {"slot": 3, "color": "Cerulean/Shell", "material": "Ice"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Maurice.png",
                    "title": "Maurice Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Maurice_1.png",
                    "title": "Maurice on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Halloween Event 2025 (Sellable Halloween 2026)
        # Famine - 4 Horsemen
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Halloween Event 2025 (Sellable Halloween 2026)",
            "subcategory_sort_order": 11,
            "theme_name": "Famine - 4 Horsemen",
            "abbreviation": None,
            "element": "Moss/Clover",
            "creator": "SeasonIs - Alidam",
            "notes": "1 of 4 Horsemen themes created for DTS's 2025 Halloween Fundraiser! (Not publicly sold until Halloween 2026)",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Cranberry", "material": "FF"},
                {"slot": 2, "color": "Moonrock", "material": "Foil"},
                {"slot": 3, "color": "Black", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Famine - 4 Horsemen.png",
                    "title": "Famine - 4 Horsemen Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Famine - 4 Horsemen_1.png",
                    "title": "Famine - 4 Horsemen on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Death - 4 Horsemen
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Halloween Event 2025 (Sellable Halloween 2026)",
            "subcategory_sort_order": 11,
            "theme_name": "Death - 4 Horsemen",
            "abbreviation": None,
            "element": "Diamond/Obsidian",
            "creator": "SeasonIs - Alidam",
            "notes": "1 of 4 Horsemen themes created for DTS's 2025 Halloween Fundraiser! (Not publicly sold until Halloween 2026)",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Smog", "material": "FF"},
                {"slot": 2, "color": "Mountain", "material": "Foil"},
                {"slot": 3, "color": "Silver", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Death - 4 Horsemen.png",
                    "title": "Death - 4 Horsemen Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Death - 4 Horsemen_1.png",
                    "title": "Death - 4 Horsemen on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },
    
    # Edible Sharkies
        # Legendary Gummy Shark
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Edible Sharkies",
            "subcategory_sort_order": 12,
            "theme_name": "Legendary Gummy Shark",
            "abbreviation": None,
            "element": "Any Element w/Blues and Whites",
            "creator": "Alidam & Dr Cracky",
            "notes": "For the kiddos at heart! Legendary C can replace ANY of the colors but it MUST be an element with blue and or white (No other colors!).",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Shell/Leg C", "material": "N/S"},
                {"slot": 2, "color": "Glow/Leg C", "material": "N/S"},
                {"slot": 3, "color": "Pearl/Leg C", "material": "N/S"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Legendary Gummy Shark.png",
                    "title": "Legendary Gummy Shark Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Legendary Gummy Shark_1.png",
                    "title": "Legendary Gummy Shark on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Gummy Shark
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Edible Sharkies",
            "subcategory_sort_order": 12,
            "theme_name": "Gummy Shark",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Alidam & Dr Cracky",
            "notes": "For the kiddos at heart! Gummy Shark is Non-Specific because we want you to be able to make it the way you love! Predates/Created Before Candy Shark",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Shell", "material": "N/S"},
                {"slot": 2, "color": "Glow", "material": "N/S"},
                {"slot": 3, "color": "Pearl", "material": "N/S"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Gummy Shark.png",
                    "title": "Gummy Shark Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Gummy Shark_1.png",
                    "title": "Gummy Shark on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Candy Shark
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Edible Sharkies",
            "subcategory_sort_order": 12,
            "theme_name": "Candy Shark",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Razputin10",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Essence", "material": "Glass"},
                {"slot": 2, "color": "Pistachio", "material": "Glass"},
                {"slot": 3, "color": "Turquoise", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Candy Shark.png",
                    "title": "Candy Shark Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Candy Shark_1.png",
                    "title": "Candy Shark on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Gothic Gummy Shark
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Edible Sharkies",
            "subcategory_sort_order": 12,
            "theme_name": "Gothic Gummy Shark",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Alidam/SeasonIs",
            "notes": "The edgiest of them all :) Gothic is the flavor of Black Licorice, and is preferably ordered to have Pitch as the majority color on dragons.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Garnet", "material": "N/S"},
                {"slot": 2, "color": "Pitch", "material": "N/S"},
                {"slot": 3, "color": "Pearl", "material": "N/S"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Gothic Gummy Shark.png",
                    "title": "Gothic Gummy Shark Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Gothic Gummy Shark_1.png",
                    "title": "Gothic Gummy Shark on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Mythical/Folk-lore
        # Snow Phoenix
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Mythical/Folk-lore",
            "subcategory_sort_order": 13,
            "theme_name": "Snow Phoenix",
            "abbreviation": None,
            "element": "Snowflake/Blue Elements",
            "creator": "C_Yangx & Kinoko",
            "notes": "The color order can be rearranged to fit the dragon it's on! (Snowflake can be White)",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Sky", "material": "Glass"},
                {"slot": 2, "color": "Snowflake", "material": "Glass"},
                {"slot": 3, "color": "Rain", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Snow Phoenix.png",
                    "title": "Snow Phoenix Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Snow Phoenix_1.png",
                    "title": "Snow Phoenix on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Anime/Animation
        # Radio Demon
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Anime/Animation",
            "subcategory_sort_order": 14,
            "theme_name": "Radio Demon",
            "abbreviation": None,
            "element": "Demon/Toxic",
            "creator": "Rynn581 & SinisterEternity",
            "notes": "Ruby can be replaced with Cranberry & both Orders are Flexible, but Neon always stays with Raspberry.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Syrah", "material": "Metal/SP"},
                {"slot": 2, "color": "Ruby", "material": "Metal/SP"},
                {"slot": 3, "color": "Raspberry", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Radio Demon.png",
                    "title": "Radio Demon Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Radio Demon_1.png",
                    "title": "Radio Demon on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Demonic Alastor
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Anime/Animation",
            "subcategory_sort_order": 14,
            "theme_name": "Demonic Alastor",
            "abbreviation": None,
            "element": "Toxic/Demon",
            "creator": "Rynn581",
            "notes": "A Radio Demon Variant. Each of the Colors are Flexible, BUT each of the Materials MUST be paired with their Own Color's Pair.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Garnet", "material": "Metal/Glass"},
                {"slot": 2, "color": "Syrah", "material": "Metal"},
                {"slot": 3, "color": "Pear", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Demonic Alastor.png",
                    "title": "Demonic Alastor Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Demonic Alastor_1.png",
                    "title": "Demonic Alastor on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Douma
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Anime/Animation",
            "subcategory_sort_order": 14,
            "theme_name": "Douma",
            "abbreviation": None,
            "element": "Rainbow (Optional)",
            "creator": "Lotus/Fall3n_starzzz",
            "notes": "Douma from Demon Slayer! Also known as Upper Moon 2. Black can be replaced with Night or Pitch. Rose can be replaced by Syrah.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Rose", "material": "SP"},
                {"slot": 2, "color": "Creme", "material": "SP"},
                {"slot": 3, "color": "Black", "material": "SP"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Douma.png",
                    "title": "Douma Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Douma_1.png",
                    "title": "Douma on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Aquatic
        # Sakana Koi
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aquatic",
            "subcategory_sort_order": 15,
            "theme_name": "Sakana Koi",
            "abbreviation": None,
            "element": "Water",
            "creator": "redrose55555",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "SP"},
                {"slot": 2, "color": "Scoria", "material": "SP"},
                {"slot": 3, "color": "Fire", "material": "SP"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Sakana Koi.png",
                    "title": "Sakana Koi Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Sakana Koi_1.png",
                    "title": "Sakana Koi on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Blistering Waves
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aquatic",
            "subcategory_sort_order": 15,
            "theme_name": "Blistering Waves",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Lyxllza/Tabbysolos",
            "notes": "Mellow can be replaced by Snowflake or Lychee! Color Order is Flexible!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mellow", "material": "Glass"},
                {"slot": 2, "color": "Seaweed", "material": "Glass"},
                {"slot": 3, "color": "Spruce", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Blistering Waves.png",
                    "title": "Blistering Waves Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Blistering Waves_1.png",
                    "title": "Blistering Waves on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Aesthetic
        # Hyperwave
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Hyperwave",
            "abbreviation": None,
            "element": "Bluefire",
            "creator": "zeisuko",
            "notes": "There is no color replacements for pitch!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Neon"},
                {"slot": 2, "color": "Aster", "material": "Neon"},
                {"slot": 3, "color": "Fuchsia", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Hyperwave.png",
                    "title": "Hyperwave Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Hyperwave_1.png",
                    "title": "Hyperwave on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Bright Hyperwave
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Bright Hyperwave",
            "abbreviation": None,
            "element": "Bluefire",
            "creator": "pressxstotdad",
            "notes": "There is no color replacements for pitch!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Neon"},
                {"slot": 2, "color": "Ocean", "material": "Neon"},
                {"slot": 3, "color": "Fuchsia", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Bright Hyperwave.png",
                    "title": "Bright Hyperwave Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Bright Hyperwave_1.png",
                    "title": "Bright Hyperwave on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Legendary Hyperwave
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Legendary Hyperwave",
            "abbreviation": None,
            "element": "Bluefire",
            "creator": "pressxstotdad",
            "notes": "There is no color replacements for pitch!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Neon"},
                {"slot": 2, "color": "Legendary", "material": "Neon"},
                {"slot": 3, "color": "Fuchsia", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Legendary Hyperwave.png",
                    "title": "Legendary Hyperwave Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Legendary Hyperwave_1.png",
                    "title": "Legendary Hyperwave on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Scarlet Wind
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Scarlet Wind",
            "abbreviation": None,
            "element": "Corrosive/Pulsar/Deepwood (Opt)",
            "creator": "SinisterEternity",
            "notes": "Jade must be dominant over Rubellite, otherwise the color order is flexible. Turquoise and Licorice's RosyBlack/Light/Boost. Doesn't end worth very high, Leg variants aren't valid.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Glass/Neon"},
                {"slot": 2, "color": "Jade", "material": "Neon"},
                {"slot": 3, "color": "Rubellite", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Scarlet Wind.png",
                    "title": "Scarlet Wind Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Scarlet Wind_1.png",
                    "title": "Scarlet Wind on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Cyberpunk
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Cyberpunk",
            "abbreviation": None,
            "element": "Toxic/Eclipse",
            "creator": "Gleashy/Rainbowprismunicorn",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Night", "material": "Neon"},
                {"slot": 2, "color": "Tulip", "material": "Neon"},
                {"slot": 3, "color": "Green", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Cyberpunk.png",
                    "title": "Cyberpunk Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Cyberpunk_1.png",
                    "title": "Cyberpunk on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Pity Party (PtP for short)
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Pity Party (PtP for short)",
            "abbreviation": "PtP",
            "element": "Non-Specific",
            "creator": "CaleiBee (Cali)",
            "notes": "Black can be replaced with Pitch or Night. Glass can be replaced with SP or Ice. The majority color is always Black/Night/Pitch then Glacier, then Flamingo.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Black", "material": "Glass"},
                {"slot": 2, "color": "Glacier", "material": "Glass"},
                {"slot": 3, "color": "Flamingo", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Pity Party.png",
                    "title": "Pity Party Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Pity Party_1.png",
                    "title": "Pity Party on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Corrupt Love Variant 1
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Corrupt Love Variant 1",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "Glass"},
                {"slot": 2, "color": "Pitch", "material": "Glass"},
                {"slot": 3, "color": "Ribbon", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Corrupt Love Variant 1.png",
                    "title": "Corrupt Love Variant 1 Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Corrupt Love Variant 1_1.png",
                    "title": "Corrupt Love Variant 1 on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Corrupt Love Variant 2
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Corrupt Love Variant 2",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "Glass"},
                {"slot": 2, "color": "Black", "material": "Glass"},
                {"slot": 3, "color": "Flamingo", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Corrupt Love Variant 2.png",
                    "title": "Corrupt Love Variant 2 Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Corrupt Love Variant 2_1.png",
                    "title": "Corrupt Love Variant 2 on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Electro
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Electro",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "AtlantisDragon",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Lemon", "material": "Glass"},
                {"slot": 2, "color": "Pitch", "material": "Glass"},
                {"slot": 3, "color": "Cool", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Electro.png",
                    "title": "Electro Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Electro_1.png",
                    "title": "Electro on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Purple Goth
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Purple Goth",
            "abbreviation": None,
            "element": "Purple or Black eles",
            "creator": "Sceleste/azrealthestarbeing",
            "notes": "Pitch can replace Black, Ice and SP mats also work for non worlds.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Black", "material": "Glass"},
                {"slot": 2, "color": "Asphalt", "material": "Glass"},
                {"slot": 3, "color": "Satin", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Purple Goth.png",
                    "title": "Purple Goth Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Purple Goth_1.png",
                    "title": "Purple Goth on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Dream
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Dream",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Average Lag Enjoyer",
            "notes": "Not to be confused with the Dream preset potion.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Rain", "material": "Neon"},
                {"slot": 2, "color": "Pitch", "material": "Glass"},
                {"slot": 3, "color": "Winter", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Dream.png",
                    "title": "Dream Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Dream_1.png",
                    "title": "Dream on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Prana Arbiter
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Aesthetic",
            "subcategory_sort_order": 16,
            "theme_name": "Prana Arbiter",
            "abbreviation": "PA",
            "element": "Gold/Shockwave/Solar Winds/Lightning",
            "creator": "Rynn581",
            "notes": "Mist should be more dominant than Scoria. White is the replacement for Mist. Neon must always be with Chestnut. Order is flexible. PA is the abbreviation.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mist", "material": "SP/Glass"},
                {"slot": 2, "color": "Chestnut", "material": "Neon"},
                {"slot": 3, "color": "Scoria", "material": "SP/Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Prana Arbiter.png",
                    "title": "Prana Arbiter Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Prana Arbiter_1.png",
                    "title": "Prana Arbiter on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Pop/Soda and Carbonated
        # Pepsi (Dexsi)
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Pop/Soda and Carbonated",
            "subcategory_sort_order": 17,
            "theme_name": "Pepsi (Dexsi)",
            "abbreviation": "Dexsi",
            "element": "Any Blue, White, or Red Ele (Optional)",
            "creator": "Alidam & Dr Cracky",
            "notes": '"That\'s What I Like." - PepsiCo. Tertiary can be any white but Whisp/White is ideal.',
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Twilight", "material": "Foil/FF"},
                {"slot": 2, "color": "Cerise", "material": "Foil/FF"},
                {"slot": 3, "color": "Whisp/White", "material": "Foil/FF"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Pepsi (Dexsi).png",
                    "title": "Pepsi (Dexsi) Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Pepsi (Dexsi)_1.png",
                    "title": "Pepsi (Dexsi) on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Orange Creamsicle Float
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Pop/Soda and Carbonated",
            "subcategory_sort_order": 17,
            "theme_name": "Orange Creamsicle Float",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "XVolvess (MrFridge)",
            "notes": "A fun summer drink! You may call this theme OC float or OCF for short since the names long.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Creme", "material": "Glass"},
                {"slot": 2, "color": "Orange", "material": "Glass"},
                {"slot": 3, "color": "Silt", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Orange Creamsicle Float.png",
                    "title": "Orange Creamsicle Float Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Orange Creamsicle Float_1.png",
                    "title": "Orange Creamsicle Float on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Crystals/Precious Metals
        # Pristine Gold
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Crystals/Precious Metals",
            "subcategory_sort_order": 18,
            "theme_name": "Pristine Gold",
            "abbreviation": None,
            "element": "Light/Angel/Gold",
            "creator": "dirnotherpetide",
            "notes": "First version was created in 2020 and was revamped in 2022; the colors can be ordered if necessary.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pelt", "material": "Glass"},
                {"slot": 2, "color": "Peanut", "material": "Glass"},
                {"slot": 3, "color": "Gold", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Pristine Gold.png",
                    "title": "Pristine Gold Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Pristine Gold_1.png",
                    "title": "Pristine Gold on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Aurora Crystal
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Crystals/Precious Metals",
            "subcategory_sort_order": 18,
            "theme_name": "Aurora Crystal",
            "abbreviation": None,
            "element": "Aurora Borealis",
            "creator": "XDetarisX",
            "notes": "The colors are allowed to be in a different order if it matches the dragon better but cool must stay dominant.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Cool", "material": "Ice/GS"},
                {"slot": 2, "color": "Aster", "material": "Ice/GS"},
                {"slot": 3, "color": "Purple", "material": "Ice/GS"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Aurora Crystal.png",
                    "title": "Aurora Crystal Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Aurora Crystal_1.png",
                    "title": "Aurora Crystal on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Pink Calcite
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Crystals/Precious Metals",
            "subcategory_sort_order": 18,
            "theme_name": "Pink Calcite",
            "abbreviation": None,
            "element": "Love/Sakura/Angel",
            "creator": "mercy & kairi",
            "notes": "White can replace the Snowflake if it's difficult to achieve.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Sakura", "material": "Glass/Ice"},
                {"slot": 2, "color": "Peony", "material": "Glass/Ice"},
                {"slot": 3, "color": "Snowflake", "material": "Glass/Ice"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Pink Calcite.png",
                    "title": "Pink Calcite Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Pink Calcite_1.png",
                    "title": "Pink Calcite on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Lavender Quartz
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Crystals/Precious Metals",
            "subcategory_sort_order": 18,
            "theme_name": "Lavender Quartz",
            "abbreviation": None,
            "element": "Angel/Non-Specific",
            "creator": "Nervoustion",
            "notes": "For materials ice or glass is okay and angel or any other element is fine.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Snowflake", "material": "SP"},
                {"slot": 2, "color": "Petal", "material": "SP"},
                {"slot": 3, "color": "Pearl", "material": "SP"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Lavender Quartz.png",
                    "title": "Lavender Quartz Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Lavender Quartz_1.png",
                    "title": "Lavender Quartz on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Boba/Milk Teas
        # Charcoal Milk Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Boba/Milk Teas",
            "subcategory_sort_order": 19,
            "theme_name": "Charcoal Milk Tea",
            "abbreviation": None,
            "element": "Dark",
            "creator": "CynNferno",
            "notes": "Orders are flexible. Black can be replaced with Pitch.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Spint", "material": "Glass"},
                {"slot": 2, "color": "Black", "material": "Glass"},
                {"slot": 3, "color": "Mist", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Charcoal Milk Tea.png",
                    "title": "Charcoal Milk Tea Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Charcoal Milk Tea_1.png",
                    "title": "Charcoal Milk Tea on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Game/Media
        # Sans
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Game/Media",
            "subcategory_sort_order": 20,
            "theme_name": "Sans",
            "abbreviation": None,
            "element": "Diamond/Abyss/Frostbite",
            "creator": "Agenttexus",
            "notes": "Materials can be swapped for patches (Quilt or SP mix of patches and quilt acceptable). Colors can be reordered to fit the dragon but the dominant color must be Cool.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Cool/Drip", "material": "Glass"},
                {"slot": 2, "color": "White", "material": "Glass"},
                {"slot": 3, "color": "Black", "material": "Neon"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Sans.png",
                    "title": "Sans Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Sans_1.png",
                    "title": "Sans on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Milkshakes
        # Cranberry Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Cranberry Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Fall3n_Ros3",
            "notes": "Materials can be pure ice, pure glass, or pure foil. Mellow and Lychee can replace Creme.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Cranberry", "material": "Notes"},
                {"slot": 2, "color": "Creme", "material": "Notes"},
                {"slot": 3, "color": "Fruit", "material": "Notes"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Cranberry Milkshake.png",
                    "title": "Cranberry Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Cranberry Milkshake_1.png",
                    "title": "Cranberry Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Cherry Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Cherry Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "fl_wret",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Creme", "material": "Glass"},
                {"slot": 2, "color": "Ruby", "material": "Glass"},
                {"slot": 3, "color": "Carmine", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Cherry Milkshake.png",
                    "title": "Cherry Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Cherry Milkshake_1.png",
                    "title": "Cherry Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Pineapple Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Pineapple Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Lysery",
            "notes": "Solid glass is acceptable though tertiary foil is preferred. Orange gummy is a stolen version. PNM is the true version.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Peanut", "material": "Glass"},
                {"slot": 2, "color": "Pelt", "material": "Glass"},
                {"slot": 3, "color": "Apricot", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Pineapple Milkshake.png",
                    "title": "Pineapple Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Pineapple Milkshake_1.png",
                    "title": "Pineapple Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Orange Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Orange Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "FloofDragons1011",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mellow", "material": "Glass"},
                {"slot": 2, "color": "Peach", "material": "Glass"},
                {"slot": 3, "color": "Yam", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Orange Milkshake.png",
                    "title": "Orange Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Orange Milkshake_1.png",
                    "title": "Orange Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Peach Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Peach Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Cusalex",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mellow", "material": "Glass"},
                {"slot": 2, "color": "Honey", "material": "Glass"},
                {"slot": 3, "color": "Peach", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Peach Milkshake.png",
                    "title": "Peach Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Peach Milkshake_1.png",
                    "title": "Peach Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Banana Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Banana Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Lychee", "material": "Glass"},
                {"slot": 2, "color": "Squash", "material": "Glass"},
                {"slot": 3, "color": "Banana", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Banana Milkshake.png",
                    "title": "Banana Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Banana Milkshake_1.png",
                    "title": "Banana Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Lemon Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Lemon Milkshake",
            "abbreviation": None,
            "element": "Angel/Diamond",
            "creator": "Alidam",
            "notes": "First version of Lemon Milkshake.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Creme", "material": "Glass/Foil"},
                {"slot": 2, "color": "Lemon", "material": "Glass/Foil"},
                {"slot": 3, "color": "Squash", "material": "Glass/Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Lemon Milkshake.png",
                    "title": "Lemon Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Lemon Milkshake_1.png",
                    "title": "Lemon Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Durian Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Durian Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "SansyMon",
            "notes": "Stinky, but very pretty. Lychee can be replaced with Creme or Mellow.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Haze", "material": "Glass"},
                {"slot": 2, "color": "Lychee", "material": "Glass"},
                {"slot": 3, "color": "Amber", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Durian Milkshake.png",
                    "title": "Durian Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Durian Milkshake_1.png",
                    "title": "Durian Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Honey Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Honey Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "vexationaire/Anger Kin",
            "notes": "A sweet, nostalgic treat!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Honey", "material": "Glass"},
                {"slot": 2, "color": "Lychee", "material": "Glass"},
                {"slot": 3, "color": "Peanut", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Honey Milkshake.png",
                    "title": "Honey Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Honey Milkshake_1.png",
                    "title": "Honey Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Starfruit Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Starfruit Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Alidam & Dr Cracky",
            "notes": "Refreshing! Foil is heavily encouraged for tertiary as it makes Lemon sparkle!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Chartreuse", "material": "Glass"},
                {"slot": 2, "color": "Snowflake", "material": "Glass"},
                {"slot": 3, "color": "Lemon", "material": "Foil"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Starfruit Milkshake.png",
                    "title": "Starfruit Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Starfruit Milkshake_1.png",
                    "title": "Starfruit Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Pear Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Pear Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "1_inthecloudss/wulfishh",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Cactus", "material": "Glass"},
                {"slot": 2, "color": "Whisp", "material": "Glass"},
                {"slot": 3, "color": "Uranium", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Pear Milkshake.png",
                    "title": "Pear Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Pear Milkshake_1.png",
                    "title": "Pear Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Green Apple Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Green Apple Milkshake",
            "abbreviation": None,
            "element": "Toxic",
            "creator": "Jeshire/Tauxik",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Peridot", "material": "Glass"},
                {"slot": 2, "color": "Cactus", "material": "Glass"},
                {"slot": 3, "color": "Green", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Green Apple Milkshake.png",
                    "title": "Green Apple Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Green Apple Milkshake_1.png",
                    "title": "Green Apple Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Kiwi Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Kiwi Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "fl_wret",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Peridot", "material": "Glass"},
                {"slot": 2, "color": "Spearmint", "material": "Glass"},
                {"slot": 3, "color": "Forest", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Kiwi Milkshake.png",
                    "title": "Kiwi Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Kiwi Milkshake_1.png",
                    "title": "Kiwi Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Mint Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Mint Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Kittiecatlover",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mint", "material": "Glass"},
                {"slot": 2, "color": "White", "material": "Glass"},
                {"slot": 3, "color": "Pistachio", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Mint Milkshake.png",
                    "title": "Mint Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Mint Milkshake_1.png",
                    "title": "Mint Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Blueberry Milkshake/Cake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Blueberry Milkshake/Cake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "vividyon",
            "notes": 'Originally "Blueberry Cake" until color ordered to become Blueberry Milkshake.',
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Winter", "material": "Glass"},
                {"slot": 2, "color": "Lychee", "material": "Glass"},
                {"slot": 3, "color": "Cloud", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Blueberry Milkshake_Cake.png",
                    "title": "Blueberry Milkshake/Cake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Blueberry Milkshake_Cake_1.png",
                    "title": "Blueberry Milkshake/Cake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Grape Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Grape Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "WhisperingLupus",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Bubble", "material": "Glass"},
                {"slot": 2, "color": "Snowflake", "material": "Glass"},
                {"slot": 3, "color": "Satin", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Grape Milkshake.png",
                    "title": "Grape Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Grape Milkshake_1.png",
                    "title": "Grape Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Blackberry Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Blackberry Milkshake",
            "abbreviation": None,
            "element": "Obsidian",
            "creator": "Aethereen",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pearl", "material": "Glass"},
                {"slot": 2, "color": "Grape", "material": "Glass"},
                {"slot": 3, "color": "Blackberry", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Blackberry Milkshake.png",
                    "title": "Blackberry Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Blackberry Milkshake_1.png",
                    "title": "Blackberry Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Raspberry Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Raspberry Milkshake",
            "abbreviation": None,
            "element": "Peppermint/Love/Angel/Bluefire",
            "creator": "Rainbowemberthefloof",
            "notes": "Creme can be replaced with Mellow as a variant!",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Flamingo", "material": "Glass"},
                {"slot": 2, "color": "Raspberry", "material": "Glass"},
                {"slot": 3, "color": "Creme", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Raspberry Milkshake.png",
                    "title": "Raspberry Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Raspberry Milkshake_1.png",
                    "title": "Raspberry Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Strawberry Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Strawberry Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Artist_Keena",
            "notes": "Originally based on Amphylis to resemble real xolotls. 'Axolotl' was renamed Strawberry Milkshake by the community and can be M-F-R or M-R-F depending on preference.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Macaron", "material": "Glass"},
                {"slot": 2, "color": "Ribbon", "material": "Glass"},
                {"slot": 3, "color": "Flamingo", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Strawberry Milkshake.png",
                    "title": "Strawberry Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Strawberry Milkshake_1.png",
                    "title": "Strawberry Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Vanilla Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Vanilla Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Dragons5678104 & vexilified",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mellow", "material": "Glass"},
                {"slot": 2, "color": "Pelt", "material": "Glass"},
                {"slot": 3, "color": "Creme", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Vanilla Milkshake.png",
                    "title": "Vanilla Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Vanilla Milkshake_1.png",
                    "title": "Vanilla Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Caramel Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Caramel Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Lychee", "material": "Glass"},
                {"slot": 2, "color": "Caramel", "material": "Glass"},
                {"slot": 3, "color": "Brown", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Caramel Milkshake.png",
                    "title": "Caramel Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Caramel Milkshake_1.png",
                    "title": "Caramel Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Coffee Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Coffee Milkshake",
            "abbreviation": None,
            "element": "Battle",
            "creator": "C_Yangx & C_Yingx",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Cappuccino", "material": "Glass"},
                {"slot": 2, "color": "Creme", "material": "Glass"},
                {"slot": 3, "color": "Chocolate", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Coffee Milkshake.png",
                    "title": "Coffee Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Coffee Milkshake_1.png",
                    "title": "Coffee Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Chocolate Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Chocolate Milkshake",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Chocolate", "material": "Glass"},
                {"slot": 2, "color": "Brownie", "material": "Glass"},
                {"slot": 3, "color": "Mellow", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Chocolate Milkshake.png",
                    "title": "Chocolate Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Chocolate Milkshake_1.png",
                    "title": "Chocolate Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Oreo Milkshake
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Milkshakes",
            "subcategory_sort_order": 21,
            "theme_name": "Oreo Milkshake",
            "abbreviation": None,
            "element": "Frostbite",
            "creator": "Tohukos, Silver",
            "notes": "Original concept by Tohukos. Converted from concept where the concept was made in dragons and sold.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Glass"},
                {"slot": 2, "color": "Silver", "material": "Glass"},
                {"slot": 3, "color": "White", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Oreo Milkshake.png",
                    "title": "Oreo Milkshake Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Oreo Milkshake_1.png",
                    "title": "Oreo Milkshake on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Teas and Caffeines
        # Blueberry Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Blueberry Tea",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Unknown",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Blue", "material": "Glass"},
                {"slot": 2, "color": "Cool", "material": "Glass"},
                {"slot": 3, "color": "Peony", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Blueberry Tea.png",
                    "title": "Blueberry Tea Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Blueberry Tea_1.png",
                    "title": "Blueberry Tea on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Peppermint Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Peppermint Tea",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "AzariTheRaptor",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Caterpillar", "material": "N/S"},
                {"slot": 2, "color": "Ivory", "material": "N/S"},
                {"slot": 3, "color": "Mantis", "material": "N/S"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Peppermint Tea.png",
                    "title": "Peppermint Tea Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Peppermint Tea_1.png",
                    "title": "Peppermint Tea on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Matcha Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Matcha Tea",
            "abbreviation": None,
            "element": "Green (Non-Specific)",
            "creator": "bentbones",
            "notes": "Lychee can be replaced with Mellow or Creme.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Caterpillar", "material": "Glass"},
                {"slot": 2, "color": "Lychee", "material": "Glass"},
                {"slot": 3, "color": "Jade", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Matcha Tea.png",
                    "title": "Matcha Tea Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Matcha Tea_1.png",
                    "title": "Matcha Tea on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Matcha Tea Leg Variant
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Matcha Tea Leg Variant",
            "abbreviation": None,
            "element": "Pulsar",
            "creator": "bentbones",
            "notes": "Made with help from CutThroat_Dival. Lychee may be replaced with Mellow or Creme.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Jade", "material": "Glass"},
                {"slot": 2, "color": "Lychee", "material": "Glass"},
                {"slot": 3, "color": "Legendary", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Matcha Tea Leg Variant.png",
                    "title": "Matcha Tea Leg Variant Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Matcha Tea Leg Variant_1.png",
                    "title": "Matcha Tea Leg Variant on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Green Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Green Tea",
            "abbreviation": None,
            "element": "Clover",
            "creator": "QueenKira416 & Fftoxy1909",
            "notes": "Element recommended but not required.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Swamp", "material": "SP"},
                {"slot": 2, "color": "Pistachio", "material": "SP"},
                {"slot": 3, "color": "Ivy", "material": "SP"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Green Tea.png",
                    "title": "Green Tea Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Green Tea_1.png",
                    "title": "Green Tea on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Honey Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Honey Tea",
            "abbreviation": None,
            "element": "Dream (optional)",
            "creator": "XxThe_shadowNxX",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Creme", "material": "Glass"},
                {"slot": 2, "color": "Honey", "material": "Glass"},
                {"slot": 3, "color": "Caramel", "material": "Glass"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Honey Tea.png","title": "Honey Tea Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Honey Tea_1.png","title": "Honey Tea on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Caramel Latte
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Caramel Latte",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Oaul",
            "notes": "Can also be Ivory, Caramel, Peach depending on the model.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Caramel", "material": "Glass"},
                {"slot": 2, "color": "Ivory", "material": "Glass"},
                {"slot": 3, "color": "Peach", "material": "Glass"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Caramel Latte.png","title": "Caramel Latte Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Caramel Latte_1.png","title": "Caramel Latte on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Mocha
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Mocha",
            "abbreviation": None,
            "element": "Light",
            "creator": "Gleashy",
            "notes": "Originally supposed to be named Mocha Cappuccino, but Cappuccino was taken.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Chocolate", "material": "Glass"},
                {"slot": 2, "color": "Cappuccino", "material": "Glass"},
                {"slot": 3, "color": "Beach", "material": "Glass"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Mocha.png","title": "Mocha Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Mocha_1.png","title": "Mocha on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Cappuccino
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Cappuccino",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "OBirdMatsaO",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Soil", "material": "N/S"},
                {"slot": 2, "color": "Hide", "material": "N/S"},
                {"slot": 3, "color": "Abyss", "material": "N/S"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Cappuccino.png","title": "Cappuccino Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Cappuccino_1.png","title": "Cappuccino on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Blackcurrant Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Blackcurrant Tea",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "sindinne",
            "notes": "The primary color can be black instead of pitch.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Glass"},
                {"slot": 2, "color": "Petal", "material": "Glass"},
                {"slot": 3, "color": "Satin", "material": "Glass"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Blackcurrant Tea.png","title": "Blackcurrant Tea Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Blackcurrant Tea_1.png","title": "Blackcurrant Tea on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Monster Energy
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Monster Energy",
            "abbreviation": None,
            "element": "Toxic/Any Light Green Element",
            "creator": "C_Yangx",
            "notes": "Black must be largest part of dragon, green second largest, white smallest.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Snowflake", "material": "Glass"},
                {"slot": 2, "color": "Pitch", "material": "Neon"},
                {"slot": 3, "color": "Malachite", "material": "Neon"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Monster Energy.png","title": "Monster Energy Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Monster Energy_1.png","title": "Monster Energy on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Butterfly Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Butterfly Tea",
            "abbreviation": None,
            "element": "Snowflake",
            "creator": "Laz3erz",
            "notes": "Formerly known as WinterBlossom but renamed Butterfly Tea.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Snowflake", "material": "Ice"},
                {"slot": 2, "color": "Depth", "material": "Ice"},
                {"slot": 3, "color": "Sky", "material": "Ice"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Butterfly Tea.png","title": "Butterfly Tea Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Butterfly Tea_1.png","title": "Butterfly Tea on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Passion Flower Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Passion Flower Tea",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Laz3erz",
            "notes": "Materials can be interchanged with Glass if desired.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Creme", "material": "SP"},
                {"slot": 2, "color": "Lavender", "material": "SP"},
                {"slot": 3, "color": "Pansy", "material": "SP"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Passion Flower Tea.png","title": "Passion Flower Tea Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Passion Flower Tea_1.png","title": "Passion Flower Tea on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Vanilla Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Vanilla Tea",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "LaZ3erz",
            "notes": "Materials can be interchanged with Glass if desired.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Creme", "material": "SP"},
                {"slot": 2, "color": "Gloom", "material": "SP"},
                {"slot": 3, "color": "Beach", "material": "SP"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Vanilla Tea.png","title": "Vanilla Tea Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Vanilla Tea_1.png","title": "Vanilla Tea on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Arizona Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Arizona Tea",
            "abbreviation": None,
            "element": "Sakura/Sugar",
            "creator": "Silkiyu",
            "notes": "Element recommended, not required.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Jade", "material": "Glass"},
                {"slot": 2, "color": "Pistachio", "material": "Glass"},
                {"slot": 3, "color": "Ribbon", "material": "Glass"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Arizona Tea.png","title": "Arizona Tea Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Arizona Tea_1.png","title": "Arizona Tea on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Lavender Iced Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Lavender Iced Tea",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Dragon5678104",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Whale", "material": "Glass"},
                {"slot": 2, "color": "Amethyst", "material": "Glass"},
                {"slot": 3, "color": "Lavender", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Lavender Iced Tea.png",
                    "title": "Lavender Iced Tea Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Lavender Iced Tea_1.png",
                    "title": "Lavender Iced Tea on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Grape Yakult Tea
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Teas and Caffeines",
            "subcategory_sort_order": 22,
            "theme_name": "Grape Yakult Tea",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "akytiwentshky",
            "notes": "Grape Yakult mixed with green tea and shortened to grape yakult tea. Can be called 'SYGT' for short. Order may be changed to fit your dragon. Charm can replace Coral.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Peanut", "material": "Glass/Ice/SP"},
                {"slot": 2, "color": "Mauve", "material": "Glass/Ice/SP"},
                {"slot": 3, "color": "Coral", "material": "Glass/Ice/SP"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Grape Yakult Tea.png",
                    "title": "Grape Yakult Tea Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Grape Yakult Tea_1.png",
                    "title": "Grape Yakult Tea on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

    # Beverages
        # Blue Raspberry Ice
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Blue Raspberry Ice",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "DrCracky / Artist_Keena",
            "notes": "Created by Artist_Keena in 2021 (Mode Official) and renamed from 'Cool' by Dr Cracky in 2023.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "Glass"},
                {"slot": 2, "color": "Sky", "material": "Glass"},
                {"slot": 3, "color": "Cool", "material": "Glass"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Blue Raspberry Ice.png","title": "Blue Raspberry Ice Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Blue Raspberry Ice_1.png","title": "Blue Raspberry Ice on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Lemonade
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Lemonade",
            "abbreviation": None,
            "element": "Angel",
            "creator": "SweetCandyDragon99",
            "notes": "Credit to shadowwolf2326 for helping make this theme.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Mellow", "material": "Glass"},
                {"slot": 2, "color": "Squash", "material": "Glass"},
                {"slot": 3, "color": "Lemon", "material": "Glass"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Lemonade.png","title": "Lemonade Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Lemonade_1.png","title": "Lemonade on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Alien Icee
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Alien Icee",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "prova",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "White", "material": "Glass"},
                {"slot": 2, "color": "Synthesizer", "material": "Glass"},
                {"slot": 3, "color": "Pea", "material": "SP"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Alien Icee.png","title": "Alien Icee Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Alien Icee_1.png","title": "Alien Icee on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Watermelon Icee
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Watermelon Icee",
            "abbreviation": None,
            "element": "Equinox/Love",
            "creator": "SkullzToxic",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Flamingo", "material": "Glass"},
                {"slot": 2, "color": "Candy", "material": "Glass"},
                {"slot": 3, "color": "Watermelon", "material": "Foil"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Watermelon Icee.png","title": "Watermelon Icee Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Watermelon Icee_1.png","title": "Watermelon Icee on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Blackberry Icee
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Blackberry Icee",
            "abbreviation": None,
            "element": "Antimatter",
            "creator": "NewbornHero2",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pitch", "material": "Glass"},
                {"slot": 2, "color": "Blackberry", "material": "Glass"},
                {"slot": 3, "color": "Grape", "material": "Glass/Ice"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Blackberry Icee.png","title": "Blackberry Icee Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Blackberry Icee_1.png","title": "Blackberry Icee on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Mango Slushy
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Mango Slushy",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "GalaxySayHi",
            "notes": "N/A",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Apricot", "material": "N/S"},
                {"slot": 2, "color": "Poppy", "material": "N/S"},
                {"slot": 3, "color": "Yam", "material": "N/S"},
            ],
            "images": [
                {"image_type": "theme_card","image_path": "images/theme_cards/Mango Slushy.png","title": "Mango Slushy Theme Card","description": "Theme reference card","sort_order": 1},
                {"image_type": "dragon_preview","image_path": "images/dragon_previews/Mango Slushy_1.png","title": "Mango Slushy on Dragon","description": "Preview on dragon body","sort_order": 1},
            ],
        },

        # Blue Lemonade
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Blue Lemonade",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "KyleBrOfloy/MolchatFocus",
            "notes": "Lychee can be replaced with Creme. Color order is flexible.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Turquoise", "material": "Glass"},
                {"slot": 2, "color": "Lychee", "material": "Glass"},
                {"slot": 3, "color": "Spruce", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Blue Lemonade.png",
                    "title": "Blue Lemonade Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Blue Lemonade_1.png",
                    "title": "Blue Lemonade on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Lavender Matcha
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Lavender Matcha",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Mlg & Cookies",
            "notes": "Inspired by the Starbucks Lavender Foam Matcha drink. Colors can change to suit the dragon. Dart can be replaced with Pansy.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Pistachio", "material": "Ice/Glass/SP"},
                {"slot": 2, "color": "Caterpillar", "material": "Ice/Glass/SP"},
                {"slot": 3, "color": "Dart", "material": "Ice/Glass/SP"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Lavender Matcha.png",
                    "title": "Lavender Matcha Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Lavender Matcha_1.png",
                    "title": "Lavender Matcha on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },

        # Lavender Frosty
        {
            "main_class_code": "CPPMT",
            "main_class_name": "Common and Popular Player Made Theme",
            "subcategory_name": "Beverages",
            "subcategory_sort_order": 23,
            "theme_name": "Lavender Frosty",
            "abbreviation": None,
            "element": "Non-Specific",
            "creator": "Silver",
            "notes": "Lychee/Creme can replace Mellow on non-world dragons.",
            "is_placeholder": 0,
            "variants": [
                {"slot": 1, "color": "Dart", "material": "Glass"},
                {"slot": 2, "color": "Mellow", "material": "Glass"},
                {"slot": 3, "color": "Ghost", "material": "Glass"},
            ],
            "images": [
                {
                    "image_type": "theme_card",
                    "image_path": "images/theme_cards/Lavender Frosty.png",
                    "title": "Lavender Frosty Theme Card",
                    "description": "Theme reference card",
                    "sort_order": 1,
                },
                {
                    "image_type": "dragon_preview",
                    "image_path": "images/dragon_previews/Lavender Frosty_1.png",
                    "title": "Lavender Frosty on Dragon",
                    "description": "Preview on dragon body",
                    "sort_order": 1,
                },
            ],
        },


]


def get_or_create_main_class(db, code: str, name: str) -> MainClass:
    main_class = db.query(MainClass).filter_by(code=code).first()
    if main_class:
        return main_class

    main_class = MainClass(code=code, name=name)
    db.add(main_class)
    db.flush()
    return main_class


def get_or_create_subcategory(
    db,
    main_class_id: int,
    name: str,
    sort_order: int = 0
) -> Subcategory:
    subcategory = db.query(Subcategory).filter_by(
        main_class_id=main_class_id,
        name=name
    ).first()

    if subcategory:
        return subcategory

    subcategory = Subcategory(
        main_class_id=main_class_id,
        name=name,
        sort_order=sort_order
    )
    db.add(subcategory)
    db.flush()
    return subcategory


def theme_exists(db, subcategory_id: int, theme_name: str) -> bool:
    existing = db.query(Theme).filter_by(
        subcategory_id=subcategory_id,
        name=theme_name
    ).first()
    return existing is not None


def import_one_theme(db, theme_data: dict) -> None:
    main_class = get_or_create_main_class(
        db,
        code=theme_data["main_class_code"],
        name=theme_data["main_class_name"],
    )

    subcategory = get_or_create_subcategory(
        db,
        main_class_id=main_class.id,
        name=theme_data["subcategory_name"],
        sort_order=theme_data.get("subcategory_sort_order", 0),
    )

    if theme_exists(db, subcategory_id=subcategory.id, theme_name=theme_data["theme_name"]):
        print(f"[SKIP] Theme already exists: {theme_data['theme_name']}")
        return

    theme = Theme(
        subcategory_id=subcategory.id,
        name=theme_data["theme_name"],
        abbreviation=theme_data.get("abbreviation"),
        element=theme_data.get("element"),
        creator=theme_data.get("creator"),
        notes=theme_data.get("notes"),
        is_placeholder=theme_data.get("is_placeholder", 0),
    )
    db.add(theme)
    db.flush()

    for variant in theme_data.get("variants", []):
        db.add(
            ThemeVariant(
                theme_id=theme.id,
                slot=variant["slot"],
                color=variant.get("color"),
                material=variant.get("material"),
            )
        )

    for image in theme_data.get("images", []):
        db.add(
            ThemeImage(
                theme_id=theme.id,
                image_type=image["image_type"],
                image_path=image["image_path"],
                title=image.get("title"),
                description=image.get("description"),
                sort_order=image.get("sort_order", 0),
            )
        )

    print(f"[OK] Imported theme: {theme.name}")


def main():
    db = SessionLocal()
    try:
        for theme_data in THEMES_TO_IMPORT:
            import_one_theme(db, theme_data)

        db.commit()
        print("Import completed successfully.")

    except Exception as e:
        db.rollback()
        print("Import failed:", e)

    finally:
        db.close()


if __name__ == "__main__":
    main()
