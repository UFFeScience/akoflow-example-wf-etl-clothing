import os

SEPARATOR = ";"
DATA_DIR = os.environ.get("DATA_DIR", "/data")
INPUT_UNION = os.path.join(DATA_DIR, "workspace", "t03_union", "union.txt")
INPUT_CLOTH = os.path.join(DATA_DIR, "input_dataset", "cloth_items.txt")
OUTPUT_PATH = os.path.join(DATA_DIR, "workspace", "t04_cartesian")


def load_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Input not found: {path}")
    with open(path, "r") as f:
        return [line.strip() for line in f if line.strip()]


def save_file(data, output_dir, filename):
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, f"{filename}.txt")
    with open(filepath, "w") as f:
        for item in data:
            f.write(f"{str(item)}\n")
    return filepath


print("=" * 50)
print("# T4: Cartesian Product (Customers x Cloth Items)")
print("=" * 50)

union_data = load_file(INPUT_UNION)
cloth_items = load_file(INPUT_CLOTH)

cartesian_product = []
for customer in union_data:
    for cloth in cloth_items:
        c_parts = customer.split(SEPARATOR)
        cl_parts = cloth.split(SEPARATOR)
        combined = SEPARATOR.join(c_parts[:7] + cl_parts[:2])
        cartesian_product.append(combined)

out = save_file(cartesian_product, OUTPUT_PATH, "cartesian_product")
print(f"  Customers   : {len(union_data)}")
print(f"  Cloth items : {len(cloth_items)}")
print(f"  Combinations: {len(cartesian_product)}")
print(f"  Output      : {out}")
print("# T4: Done")
