import os

SEPARATOR = ";"
DATA_DIR = os.environ.get("DATA_DIR", "/data")
INPUT_US = os.path.join(DATA_DIR, "workspace", "t02_filter", "united_states", "united_states.txt")
INPUT_EU = os.path.join(DATA_DIR, "workspace", "t02_filter", "europe", "europe.txt")
OUTPUT_PATH = os.path.join(DATA_DIR, "workspace", "t03_union")


def load_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Input not found: {path}\n  -> Run 02-filter.py first.")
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
print("# T3: Union")
print("=" * 50)

us = load_file(INPUT_US)
eu = load_file(INPUT_EU)
union_data = us + eu

out = save_file(union_data, OUTPUT_PATH, "union")
print(f"  United States : {len(us)} records")
print(f"  Europe        : {len(eu)} records")
print(f"  Union total   : {len(union_data)} records")
print(f"  Output        : {out}")
print("# T3: Done")
