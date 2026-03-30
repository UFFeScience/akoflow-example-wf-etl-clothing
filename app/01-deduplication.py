import os

SEPARATOR = ";"
DATA_DIR = os.environ.get("DATA_DIR", "/data")
INPUT_PATH = os.path.join(DATA_DIR, "workspace", "t00_loading", "customer_lists.txt")
OUTPUT_PATH = os.path.join(DATA_DIR, "workspace", "t01_deduplication")


def load_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Input not found: {path}\n  -> Run 00-loading.py first.")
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
print("# T1: Deduplication")
print("=" * 50)

data = load_file(INPUT_PATH)
before = len(data)

deduplication = list(set(data))
after = len(deduplication)

out = save_file(deduplication, OUTPUT_PATH, "deduplication")
print(f"  Input    : {before} records")
print(f"  Output   : {after} records")
print(f"  Removed  : {before - after} duplicates")
print(f"  File     : {out}")
print("# T1: Done")
