import os

SEPARATOR = ";"
DATA_DIR = os.environ.get("DATA_DIR", "/data")
INPUT_PATH = os.path.join(DATA_DIR, "workspace", "t01_deduplication", "deduplication.txt")
OUTPUT_US = os.path.join(DATA_DIR, "workspace", "t02_filter", "united_states")
OUTPUT_EU = os.path.join(DATA_DIR, "workspace", "t02_filter", "europe")


def load_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Input not found: {path}\n  -> Run 01-deduplication.py first.")
    with open(path, "r") as f:
        return [line.strip() for line in f if line.strip()]


def save_file(data, output_dir, filename):
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, f"{filename}.txt")
    with open(filepath, "w") as f:
        for item in data:
            f.write(f"{str(item)}\n")
    return filepath


def filter_by_country(data, attribute_index, country_name):
    return [
        row for row in data
        if len(row.split(SEPARATOR)) > attribute_index
        and row.split(SEPARATOR)[attribute_index].lower() == country_name.lower()
    ]


print("=" * 50)
print("# T2: Filter by Countries")
print("=" * 50)

data = load_file(INPUT_PATH)
print(f"  Input: {len(data)} records")

us = filter_by_country(data, 1, "united_states")
eu = filter_by_country(data, 2, "europe")

out_us = save_file(us, OUTPUT_US, "united_states")
out_eu = save_file(eu, OUTPUT_EU, "europe")

print(f"\n  [United States] {len(us)} records -> {out_us}")
print(f"  [Europe]        {len(eu)} records -> {out_eu}")
print("# T2: Done")
