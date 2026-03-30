#!/usr/bin/env bash
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
IMAGE="akoflow/akoflow-example-wf-etl-clothing:latest"
VOLUME="etl-workspace"
INPUT_DATASET="${SCRIPT_DIR}/input_dataset"

echo "=========================================="
echo " ETL Pipeline - Run All Activities"
echo "=========================================="

echo ""
echo ">> Creating shared volume '${VOLUME}'..."
docker volume create "${VOLUME}" > /dev/null

scripts=(00-loading 01-deduplication 02-filter 03-union 04-cartesian 05-prediction 06-aggregation)

for script in "${scripts[@]}"; do
  echo ""
  echo ">> Running ${script}.py..."
  docker run --rm \
    -v "${VOLUME}:/data" \
    -v "${INPUT_DATASET}:/data/input_dataset:ro" \
    "${IMAGE}" \
    python "/akoflow-wfa-shared/${script}.py"
done

echo ""
echo "=========================================="
echo " Pipeline completed successfully."
echo "=========================================="
echo ""
echo " To inspect results:"
echo "   docker run --rm -v ${VOLUME}:/data alpine find /data/workspace -type f"
