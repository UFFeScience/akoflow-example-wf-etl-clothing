import os
from collections import defaultdict

SEPARATOR = ";"
DATA_DIR = os.environ.get("DATA_DIR", "/data")
INPUT_PATH = os.path.join(DATA_DIR, "workspace", "t05_prediction", "prediction.txt")
OUTPUT_PATH = os.path.join(DATA_DIR, "workspace", "t06_aggregation")


def load_file(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Input not found: {path}\n  -> Run 05-prediction.py first.")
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
print("# T6: Aggregation")
print("=" * 50)

data = load_file(INPUT_PATH)
print(f"  Input: {len(data)} prediction records")

agg_map = defaultdict(float)
for row in data:
    parts = row.split(SEPARATOR)
    if len(parts) >= 4:
        cloth_id = parts[2]
        score = float(parts[3])
        agg_map[cloth_id] += score * 10

aggregation = [
    f"{cloth_id}{SEPARATOR}{int(total)}"
    for cloth_id, total in sorted(agg_map.items())
]

out = save_file(aggregation, OUTPUT_PATH, "aggregation")

print(f"\n  Aggregated scores per cloth item:")
for line in aggregation:
    parts = line.split(SEPARATOR)
    print(f"    {parts[0]:12s} -> {parts[1]}")

print(f"\n  Output: {out}")
print("# T6: Done")
