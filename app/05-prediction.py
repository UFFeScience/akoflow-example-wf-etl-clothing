import os

SEPARATOR = ";"
DATA_DIR = os.environ.get("DATA_DIR", "/data")
INPUT_CARTESIAN = os.path.join(DATA_DIR, "workspace", "t04_cartesian", "cartesian_product.txt")
INPUT_PATTERNS = os.path.join(DATA_DIR, "input_dataset", "buying_patterns.txt")
OUTPUT_PATH = os.path.join(DATA_DIR, "workspace", "t05_prediction")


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


def calculate_similarity(customer_cloth_row, pattern_row):
    parts_cc = customer_cloth_row.split(SEPARATOR)
    parts_p = pattern_row.split(SEPARATOR)
    customer_id = parts_cc[0]
    cloth_id = parts_cc[7] if len(parts_cc) > 7 else "UNKNOWN"
    pattern_id = parts_p[0]
    score = 0.85  # replace with a real distance/ML function as needed
    return f"{customer_id}{SEPARATOR}{pattern_id}{SEPARATOR}{cloth_id}{SEPARATOR}{score}"


print("=" * 50)
print("# T5: Prediction")
print("=" * 50)

cartesian_product = load_file(INPUT_CARTESIAN)
buying_patterns = load_file(INPUT_PATTERNS)

print(f"  Cartesian rows : {len(cartesian_product)}")
print(f"  Patterns       : {len(buying_patterns)}")

predictions_map = {}
for cp_row in cartesian_product:
    for pattern in buying_patterns:
        sim_result = calculate_similarity(cp_row, pattern)
        parts = sim_result.split(SEPARATOR)
        key = (parts[0], parts[2])
        pattern_name = parts[1]
        score = float(parts[3])
        if key not in predictions_map or score > predictions_map[key][1]:
            predictions_map[key] = (pattern_name, score)

prediction_results = []
for (cust_id, cloth_id), (pattern_name, score) in predictions_map.items():
    prediction_results.append(
        f"{cust_id}{SEPARATOR}{pattern_name}{SEPARATOR}{cloth_id}{SEPARATOR}{score:.2f}"
    )

out = save_file(prediction_results, OUTPUT_PATH, "prediction")
print(f"  Predictions    : {len(prediction_results)}")
print(f"  Output         : {out}")
print("# T5: Done")
