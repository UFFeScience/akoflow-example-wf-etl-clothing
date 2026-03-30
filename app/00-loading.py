import os

SEPARATOR = ";"
DATA_DIR = os.environ.get("DATA_DIR", "/data")
INPUT_PATH = os.path.join(DATA_DIR, "input_dataset")
OUTPUT_PATH = os.path.join(DATA_DIR, "workspace", "t00_loading")


def load_file(path):
    if not os.path.exists(path):
        return []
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
print("# T0: Loading")
print("=" * 50)

customer_lists = []
for i in range(1, 5):
    path = os.path.join(INPUT_PATH, f"customer_list{i}.txt")
    loaded = load_file(path)
    customer_lists.extend(loaded)
    print(f"  [customer_list{i}.txt] -> {len(loaded)} records")

out = save_file(customer_lists, OUTPUT_PATH, "customer_lists")
print(f"\n  Total loaded : {len(customer_lists)} records")
print(f"  Output       : {out}")
print("# T0: Done")
