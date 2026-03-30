# ETL Pipeline — Single Image, Containerized Activities

Each ETL transformation runs as an **independent container invocation** from a **single Docker image** (`akoflow/akoflow-example-wf-etl-clothing:latest`).  
The pipeline is declared in [`workflow.yaml`](workflow.yaml) following the **AkoFlow** spec.  
Intermediate results are shared via a named Docker volume (`etl-workspace`).  
The `input_dataset/` folder is bind-mounted read-only from the host.

---

## Project structure

```
etl-vldb-demo/
├── app/                        # one script per ETL step (all baked into one image)
│   ├── 00-loading.py
│   ├── 01-deduplication.py
│   ├── 02-filter.py
│   ├── 03-union.py
│   ├── 04-cartesian.py
│   ├── 05-prediction.py
│   └── 06-aggregation.py
├── input_dataset/              # input files (bind-mounted read-only into containers)
│   ├── customer_list1.txt
│   ├── customer_list2.txt
│   ├── customer_list3.txt
│   ├── customer_list4.txt
│   ├── cloth_items.txt
│   └── buying_patterns.txt
├── Dockerfile                  # single image definition
├── workflow.yaml               # AkoFlow DAG definition
├── ETL_Demo_VLDB.ipynb         # original notebook
├── build.sh                    # builds the image
└── run.sh                      # runs the full pipeline locally
```

---

## workflow.yaml (AkoFlow DAG)

The pipeline is expressed as a DAG where each activity maps to one Python script:

```
t00-loading
    │
t01-deduplication
    │
t02-filter
    │
t03-union
    │
t04-cartesian
    │
t05-prediction
    │
t06-aggregation
```

Each activity in [`workflow.yaml`](workflow.yaml) runs:

```yaml
run: |
  python /app/XX-stepname.py
```

---

## Data flow (shared volume `/data`)

```
input_dataset/
  customer_list{1..4}.txt  ──► [00-loading]       workspace/t00_loading/customer_lists.txt
                                                              │
                               [01-deduplication] workspace/t01_deduplication/deduplication.txt
                                                              │
                               [02-filter]        workspace/t02_filter/united_states/united_states.txt
                                                  workspace/t02_filter/europe/europe.txt
                                                              │
                               [03-union]         workspace/t03_union/union.txt
                                                              │
  input_dataset/cloth_items.txt ────────────────────────────►│
                               [04-cartesian]     workspace/t04_cartesian/cartesian_product.txt
                                                              │
  input_dataset/buying_patterns.txt ───────────────────────►│
                               [05-prediction]    workspace/t05_prediction/prediction.txt
                                                              │
                               [06-aggregation]   workspace/t06_aggregation/aggregation.txt
```

---

## Quick start

### 1 – Build the image

```bash
chmod +x build.sh run.sh
./build.sh
```

### 2a – Run the full pipeline

```bash
./run.sh
```

### 2b – Run each step individually

```bash
docker volume create etl-workspace
INPUT="$(pwd)/input_dataset"

docker run --rm -v etl-workspace:/data -v "${INPUT}:/data/input_dataset:ro" akoflow/akoflow-example-wf-etl-clothing:latest python /app/00-loading.py
docker run --rm -v etl-workspace:/data -v "${INPUT}:/data/input_dataset:ro" akoflow/akoflow-example-wf-etl-clothing:latest python /app/01-deduplication.py
docker run --rm -v etl-workspace:/data -v "${INPUT}:/data/input_dataset:ro" akoflow/akoflow-example-wf-etl-clothing:latest python /app/02-filter.py
docker run --rm -v etl-workspace:/data -v "${INPUT}:/data/input_dataset:ro" akoflow/akoflow-example-wf-etl-clothing:latest python /app/03-union.py
docker run --rm -v etl-workspace:/data -v "${INPUT}:/data/input_dataset:ro" akoflow/akoflow-example-wf-etl-clothing:latest python /app/04-cartesian.py
docker run --rm -v etl-workspace:/data -v "${INPUT}:/data/input_dataset:ro" akoflow/akoflow-example-wf-etl-clothing:latest python /app/05-prediction.py
docker run --rm -v etl-workspace:/data -v "${INPUT}:/data/input_dataset:ro" akoflow/akoflow-example-wf-etl-clothing:latest python /app/06-aggregation.py
```

### 3 – Inspect results

```bash
docker run --rm -v etl-workspace:/data alpine find /data/workspace -type f
docker run --rm -v etl-workspace:/data alpine cat /data/workspace/t06_aggregation/aggregation.txt
```

### 4 – Clean up

```bash
docker volume rm etl-workspace
```

---

## Environment variable

All scripts respect `DATA_DIR` (default `/data`):

```bash
docker run --rm \
  -v etl-workspace:/mydata \
  -v "$(pwd)/input_dataset:/mydata/input_dataset:ro" \
  -e DATA_DIR=/mydata \
  akoflow/akoflow-example-wf-etl-clothing:latest python /app/00-loading.py
```
