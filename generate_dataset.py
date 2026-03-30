import random
import os

random.seed(42)

OUTPUT = "/Users/ovvesley/etl-vldb-demo/input_dataset"

EUROPEAN_COUNTRIES = [
    "Germany", "France", "Italy", "Spain", "Poland", "Romania", "Netherlands",
    "Belgium", "Sweden", "Austria", "Switzerland", "Portugal", "Denmark", "Finland",
    "Norway", "Czech_Republic", "Hungary", "Slovakia", "Ireland", "Croatia",
    "Serbia", "Bulgaria", "Greece", "Albania", "Slovenia", "Lithuania", "Latvia",
    "Estonia", "Luxembourg", "Malta", "Cyprus", "San_Marino", "Andorra",
]
US_COUNTRY = "United_States"
OTHER_COUNTRIES = [
    ("Brazil", "South_America"), ("Japan", "Asia"), ("China", "Asia"),
    ("India", "Asia"), ("Australia", "Oceania"), ("Canada", "North_America"),
    ("Mexico", "North_America"), ("Argentina", "South_America"),
    ("Nigeria", "Africa"), ("Kenya", "Africa"), ("Egypt", "Africa"),
    ("South_Africa", "Africa"), ("Turkey", "Asia"), ("Saudi_Arabia", "Asia"),
]
GENDERS = ["male", "female"]
STATUSES = ["single", "married", "divorced", "widow"]

CLOTH_TYPES = [
    "tshirt", "jeans", "dress", "jacket", "coat", "sweater", "shorts",
    "skirt", "blazer", "suit", "hoodie", "cardigan", "vest", "polo", "shirt",
]


def make_customer(cid, country, continent):
    age = random.randint(18, 90)
    gender = random.choice(GENDERS)
    score = random.randint(0, 5)
    status = random.choice(STATUSES)
    return f"{cid};{country};{continent};{age};{gender};{score};{status}"


# ── Customer lists: 3000 records each ────────────────────────────────────────
RECORDS_PER_FILE = 3000
all_ids = list(range(1, RECORDS_PER_FILE * 4 + 1))
random.shuffle(all_ids)

for file_num in range(1, 5):
    chunk = all_ids[(file_num - 1) * RECORDS_PER_FILE: file_num * RECORDS_PER_FILE]
    rows = []
    for cid in chunk:
        r = random.random()
        if r < 0.50:
            country = random.choice(EUROPEAN_COUNTRIES)
            continent = "Europe"
        elif r < 0.75:
            country = US_COUNTRY
            continent = "North_America"
        else:
            pair = random.choice(OTHER_COUNTRIES)
            country, continent = pair
        rows.append(make_customer(cid, country, continent))
    path = os.path.join(OUTPUT, f"customer_list{file_num}.txt")
    with open(path, "w") as f:
        f.write("\n".join(rows) + "\n")
    print(f"  customer_list{file_num}.txt -> {len(rows)} records")

# ── Cloth items: 100 items ────────────────────────────────────────────────────
cloth_rows = []
for i in range(1, 101):
    ctype = CLOTH_TYPES[(i - 1) % len(CLOTH_TYPES)]
    cloth_rows.append(f"{i};{ctype}-{i}")
with open(os.path.join(OUTPUT, "cloth_items.txt"), "w") as f:
    f.write("\n".join(cloth_rows) + "\n")
print(f"  cloth_items.txt     -> {len(cloth_rows)} items")

# ── Buying patterns: 300 patterns ────────────────────────────────────────────
pattern_rows = []
row_id = 0
for pid in range(30):
    for _ in range(10):
        country = random.choice(EUROPEAN_COUNTRIES + [US_COUNTRY])
        continent = "Europe" if country != US_COUNTRY else "North_America"
        age = random.randint(18, 90)
        gender = random.choice(GENDERS)
        score = random.randint(0, 5)
        status = random.choice(STATUSES)
        pattern_rows.append(
            f"{row_id};{pid};{country};{continent};{age};{gender};{score};{status}"
        )
        row_id += 1
with open(os.path.join(OUTPUT, "buying_patterns.txt"), "w") as f:
    f.write("\n".join(pattern_rows) + "\n")
print(f"  buying_patterns.txt -> {len(pattern_rows)} patterns")

print()
unique_customers = int(RECORDS_PER_FILE * 4 * 0.95)
filtered = int(unique_customers * 0.75)
t4 = filtered * len(cloth_rows)
t5 = t4 * len(pattern_rows)
print(f"Expected scale after dedup + filter (approx):")
print(f"  ~{filtered:,} customers")
print(f"  T4 cartesian rows : ~{t4:,}")
print(f"  T5 iterations     : ~{t5:,}")
