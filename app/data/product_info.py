"""
Product Information Database for FreshVision
Contains nutrition, storage tips, and fun facts for supported fruits and vegetables.
"""

PRODUCT_INFO = {
    "freshapples": {
        "status": "Fresh",
        "nutrition": {
            "calories": "52 kcal",
            "vitamin_c": "14%",
            "potassium": "107 mg"
        },
        "storage": {
            "temp": "0-4°C (Refrigerator)",
            "duration": "4-6 weeks",
            "tips": "Store in the crisper drawer. Keep away from other ethylene-sensitive produce."
        },
        "fun_fact": "Apples float in water because 25% of their volume is actually air!"
    },
    "rottenapples": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Do not consume. Compost if possible to avoid waste."
        },
        "fun_fact": "One bad apple really can spoil the bunch due to released ethylene gas."
    },
    "freshbanana": {
        "status": "Fresh",
        "nutrition": {
            "calories": "89 kcal",
            "vitamin_c": "14%",
            "potassium": "358 mg"
        },
        "storage": {
            "temp": "Room Temperature",
            "duration": "5-7 days",
            "tips": "Hang bananas to prevent bruising. Do not refrigerate as skin will turn black."
        },
        "fun_fact": "Bananas are berries, but strawberries aren't!"
    },
    "rottenbanana": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Overripe bananas can be used for banana bread, but moldy ones must be discarded."
        },
        "fun_fact": "Bananas are radioactive due to potassium, but you'd need to eat 10 million at once to die."
    },
    "freshorange": {
        "status": "Fresh",
        "nutrition": {
            "calories": "47 kcal",
            "vitamin_c": "88%",
            "potassium": "181 mg"
        },
        "storage": {
            "temp": "Room Temp / Fridge",
            "duration": "1 week / 1 month",
            "tips": "Store in a mesh bag for air circulation."
        },
        "fun_fact": "Oranges were not named after the color; the color was named after the fruit!"
    },
    "rottenorange": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Mold on oranges can spread quickly. Discard immediately."
        },
        "fun_fact": "Oranges are actually a hybrid of pomelo and mandarin."
    },
    "freshpotato": {
        "status": "Fresh",
        "nutrition": {
            "calories": "77 kcal",
            "vitamin_c": "32%",
            "potassium": "421 mg"
        },
        "storage": {
            "temp": "7-10°C (Cool, Dark)",
            "duration": "2-3 months",
            "tips": "Store in a dark, dry place. Avoid onions as they accelerate sprouting."
        },
        "fun_fact": "Potatoes were the first vegetable grown in space."
    },
    "rottenpotato": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Discard if green, sprouted, or mushy. Green parts contain solanine toxin."
        },
        "fun_fact": "The 'eyes' of a potato are actually dormant buds."
    },
    "freshtomato": {
        "status": "Fresh",
        "nutrition": {
            "calories": "18 kcal",
            "vitamin_c": "28%",
            "potassium": "237 mg"
        },
        "storage": {
            "temp": "Room Temperature",
            "duration": "1 week",
            "tips": "Store stem-side down. Refrigeration ruins texture and flavor."
        },
        "fun_fact": "Tomatoes are legally vegetables in the US (thanks to a 1893 court case) but botanically fruits."
    },
    "rottentomato": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Mushy or leaking tomatoes should be composted."
        },
        "fun_fact": "The biggest tomato fight in the world happens in Spain, called La Tomatina."
    },
    "freshcucumber": {
        "status": "Fresh",
        "nutrition": {
            "calories": "15 kcal",
            "vitamin_k": "16%",
            "water": "95%"
        },
        "storage": {
            "temp": "10-12°C",
            "duration": "1 week",
            "tips": "Wrap in paper towel to absorb excess moisture."
        },
        "fun_fact": "Cucumbers are 95% water, making them great for hydration."
    },
    "rottencucumber": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Slimy or soft spots indicate spoilage."
        },
        "fun_fact": "Cucumbers can cure bad breath!"
    },
    "freshokra": {
        "status": "Fresh",
        "nutrition": {
            "calories": "33 kcal",
            "vitamin_c": "38%",
            "magnesium": "14%"
        },
        "storage": {
            "temp": "7-10°C",
            "duration": "2-3 days",
            "tips": "Store in a paper bag in the warmest part of the fridge."
        },
        "fun_fact": "Okra is related to hibiscus and cotton."
    },
    "rottenokra": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Blackening tips and slime indicate it's bad."
        },
        "fun_fact": "Roasted okra seeds were used as a coffee substitute during the Civil War."
    },
    "freshcapsicum": {
        "status": "Fresh",
        "nutrition": {
            "calories": "20 kcal",
            "vitamin_c": "200%+",
            "vitamin_a": "10%"
        },
        "storage": {
            "temp": "7-13°C",
            "duration": "1-2 weeks",
            "tips": "Keep dry. Moisture causes rapid rot."
        },
        "fun_fact": "Red peppers are just green peppers that have been left on the vine longer."
    },
    "rottencapsicum": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Soft, wrinkled skin or dark spots mean it's time to toss."
        },
        "fun_fact": "Capsicum contains capsaicin, which tricks your brain into thinking it's burning."
    },
    "freshbittergourd": {
        "status": "Fresh",
        "nutrition": {
            "calories": "17 kcal",
            "vitamin_c": "140%",
            "iron": "4%"
        },
        "storage": {
            "temp": "Refrigerate",
            "duration": "3-5 days",
            "tips": "Wrap in paper towel and place in a perforated bag."
        },
        "fun_fact": "Bitter gourd contains compounds that can act like insulin."
    },
    "rottenbittergourd": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "If it turns yellow or orange and gets soft, it's overripe or spoiling."
        },
        "fun_fact": "It's one of the most bitter edible vegetables in the world."
    },
    
    # Defaults in case of mismatch
    "default_fresh": {
        "status": "Fresh",
        "nutrition": {
            "calories": "Unknown",
            "vitamin_c": "Unknown",
            "potassium": "Unknown"
        },
        "storage": {
            "temp": "Cool/Dry",
            "duration": "Unknown",
            "tips": "General advice: Wash only before eating."
        },
        "fun_fact": "Eating fresh produce is key to a healthy diet!"
    },
    "default_rotten": {
        "status": "Rotten",
        "nutrition": None,
        "storage": {
            "temp": "N/A",
            "duration": "Immediate disposal",
            "tips": "Food safety first! When in doubt, throw it out."
        },
        "fun_fact": "Rotting is part of nature's recycling process."
    }
}
