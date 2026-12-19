"""
Run once to seed the database with the 12 KALDASN products.
  source venv/bin/activate
  python seed.py
"""
import sys, json
from app.database import engine, SessionLocal, Base
from app.models.product import Product

Base.metadata.create_all(bind=engine)

PRODUCTS = [
    dict(
        name="Katana, signature edition",
        description="A display katana with a tapered blade, diamond-wrapped grip and gold fittings, printed in silk PLA and hand finished.",
        significance="The blade stands for discipline and resolve, the same grit we bring to every difficult print. Made to be kept, not used.",
        price=4499,
        category="Collectibles",
        material="Silk PLA, hand finished",
        in_stock=True,
        color_options=json.dumps(["#C9A227"]),
        specs=json.dumps({"Material": "Silk PLA, hand finished", "Length": "60 cm with stand", "Print time": "38 hours", "Ships": "In 5–7 days"}),
    ),
    dict(
        name="Chibi companion",
        description="A limited-drop character with outfit and hair printed in separate colours, so you can mix and match your own.",
        significance="A small, cheerful reminder that creativity can be playful. Each one is assembled from independently coloured parts.",
        price=1299,
        category="Characters",
        material="PLA, two-part colour",
        in_stock=True,
        color_options=json.dumps(["#E7B8A0"]),
        specs=json.dumps({"Material": "PLA, two-part colour", "Height": "12 cm", "Print time": "9 hours", "Ships": "In 3–4 days"}),
    ),
    dict(
        name="Folding chess book",
        description="Closes shut like a hardbound book, spine and cover included. Open it and a full 8×8 board unfolds with every piece in place.",
        significance="Strategy is patience and precision. The book form keeps the whole game, and its quiet discipline, on a single shelf.",
        price=3799,
        category="Tabletop & games",
        material="PETG case, PLA pieces",
        in_stock=True,
        color_options=json.dumps(["#5E3324"]),
        specs=json.dumps({"Material": "PETG case, PLA pieces", "Size": "26 × 26 cm open", "Print time": "31 hours", "Ships": "In 5–7 days"}),
    ),
    dict(
        name="Trishul desk stand",
        description="A weighted trident on a crescent base, drawn from the same geometry as our seal.",
        significance="The three prongs read as creation, preservation and dissolution: past, present and future held on one axis.",
        price=2199,
        category="Collectibles",
        material="Silk PLA on weighted base",
        in_stock=True,
        color_options=json.dumps(["#C9A227"]),
        specs=json.dumps({"Material": "Silk PLA on weighted base", "Height": "24 cm", "Print time": "14 hours", "Ships": "In 3–4 days"}),
    ),
    dict(
        name="Crescent moon lamp",
        description="A translucent crescent that glows warm white. USB-C powered, with a soft dimmer on the base.",
        significance="The waxing moon marks growth and new beginnings, a calm light for the end of a long day.",
        price=2599,
        category="Home decor",
        material="Translucent PETG",
        in_stock=True,
        color_options=json.dumps(["#EAE4D7"]),
        specs=json.dumps({"Material": "Translucent PETG", "Height": "20 cm", "Power": "USB-C, dimmable", "Ships": "In 4–5 days"}),
    ),
    dict(
        name="Ribbed spiral vase",
        description="A tall, spiralled vase printed in one continuous line, watertight for fresh stems.",
        significance="Printed in a single unbroken path, it is a quiet study in precision: one line, no seams.",
        price=1499,
        category="Home decor",
        material="PETG, watertight",
        in_stock=True,
        color_options=json.dumps(["#0E4A50"]),
        specs=json.dumps({"Material": "PETG, watertight", "Height": "28 cm", "Print time": "11 hours", "Ships": "In 3–4 days"}),
    ),
    dict(
        name="Guardian bust",
        description="A stone-finish guardian bust with sculpted detail, printed in resin for crisp edges.",
        significance="Guardians stand watch at thresholds. This one keeps your desk, or your doorway, in good company.",
        price=3299,
        category="Characters",
        material="Resin, stone finish",
        in_stock=True,
        color_options=json.dumps(["#8C8577"]),
        specs=json.dumps({"Material": "Resin, stone finish", "Height": "18 cm", "Print time": "16 hours", "Ships": "In 5–6 days"}),
    ),
    dict(
        name="Adventurer dice tower",
        description="A castle-style dice tower with internal baffles for a fair, satisfying roll every time.",
        significance="Fairness built into the structure. Every roll tumbles through the same carefully tuned path.",
        price=1899,
        category="Tabletop & games",
        material="PLA",
        in_stock=True,
        color_options=json.dumps(["#252130"]),
        specs=json.dumps({"Material": "PLA", "Height": "22 cm", "Print time": "19 hours", "Ships": "In 4–5 days"}),
    ),
    dict(
        name="Orbit sculpture",
        description="A sphere held inside a tilted ring, balanced to sit perfectly on any shelf.",
        significance="A reminder that everything moves in cycles. Kāl, time, turns; the form stays still.",
        price=1999,
        category="Home decor",
        material="Silk PLA",
        in_stock=True,
        color_options=json.dumps(["#C9A227"]),
        specs=json.dumps({"Material": "Silk PLA", "Diameter": "16 cm", "Print time": "12 hours", "Ships": "In 3–4 days"}),
    ),
    dict(
        name="Gear cable organiser",
        description="A set of three interlocking gear clips that keep charging cables tidy on the edge of your desk.",
        significance="Small, exact and useful every day. Precision does not have to be grand to matter.",
        price=599,
        category="Desk & utility",
        material="TPU, flexible grip",
        in_stock=True,
        color_options=json.dumps(["#1C1A22"]),
        specs=json.dumps({"Material": "TPU, flexible grip", "Pack": "Set of 3", "Print time": "3 hours", "Ships": "In 2–3 days"}),
    ),
    dict(
        name="Temple architecture model",
        description="A scale model of a stepped shikhara temple, printed in fine layers to hold every tier and cornice.",
        significance="Built tier by tier, the way the originals were: patient work that raises the bar with every level.",
        price=5499,
        category="Architecture",
        material="Resin, ash finish",
        in_stock=True,
        color_options=json.dumps(["#D9CBB0"]),
        specs=json.dumps({"Material": "Resin, ash finish", "Height": "30 cm", "Print time": "42 hours", "Ships": "In 8–10 days"}),
    ),
    dict(
        name="Phone and card stand",
        description="A weighted stand that holds your phone upright and keeps a few cards in the slot behind it.",
        significance="Everyday objects deserve the same care as the showpieces. This one is used a hundred times a day.",
        price=799,
        category="Desk & utility",
        material="PLA, matte",
        in_stock=True,
        color_options=json.dumps(["#5E3324"]),
        specs=json.dumps({"Material": "PLA, matte", "Size": "9 × 8 × 11 cm", "Print time": "4 hours", "Ships": "In 2–3 days"}),
    ),
]

db = SessionLocal()
existing = db.query(Product).count()
if existing > 0:
    # Drop and re-seed to pick up new columns
    db.query(Product).delete()
    db.commit()
    print("Cleared existing products for re-seed.")

for p in PRODUCTS:
    db.add(Product(**p))
db.commit()
print(f"✓ Seeded {len(PRODUCTS)} products.")
db.close()
