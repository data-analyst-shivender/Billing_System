import sqlite3

conn = sqlite3.connect("item_list.sqlite")
cur = conn.cursor()

TABLE_NAME = "Restro"
COL_NAME = "Items"
COL_PRICE = "Prices"

items = [
("plain roti",10), ("butter roti",15), ("tandoori roti",20),
("plain naan",30), ("butter naan",40),

("plain rice",50), ("jeera rice",70), ("veg pulao",80),

("dal tadka",80), ("dal fry",70),

("paneer butter masala",100), ("shahi paneer",100),
("kadai paneer",100), ("matar paneer",90), ("paneer bhurji",90),

("kadai mushroom",90), ("mushroom masala",90),

("malai kofta",90), ("veg kofta curry",80),

("soya chaap masala",90), ("tandoori chaap",100),

("bhindi masala",80), ("baingan bharta",80),
("aloo gobhi",70), ("mix veg",80),
("veg kolhapuri",90), ("veg handi",90),

("paneer tikka",100), ("mushroom tikka",90),
("hara bhara kebab",80), ("veg seekh kebab",90),

("veg cutlet",60), ("cheese corn balls",80),

("samosa",20), ("samosa chaat",50), ("kachori",25),

("dahi bhalla",60), ("papdi chaat",50),

("chai",20), ("coffee",30),

("sweet lassi",50), ("masala chaas",30),

("cold drink",40), ("mineral water",20),

("gulab jamun",40), ("jalebi",50), ("kulfi",40),

("ice cream vanilla",30), ("chocolate shake",70), ("cold coffee",70)
]

# 🔥 yaha magic ho raha h
formatted_items = [(name.capitalize(), price) for name, price in items]

query = f"INSERT OR IGNORE INTO {TABLE_NAME} ({COL_NAME}, {COL_PRICE}) VALUES (?, ?)"

cur.executemany(query, formatted_items)

conn.commit()
conn.close()

print("✅ Proper format me data insert ho gaya bhai!")