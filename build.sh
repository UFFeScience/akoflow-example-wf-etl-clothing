#!/usr/bin/env bash
set -e

IMAGE="akoflow/akoflow-example-wf-etl-clothing:latest"

echo "=========================================="
echo " ETL Pipeline - Build Docker Image"
echo " Platforms: linux/amd64, linux/arm64"
echo "=========================================="

# Ensure a buildx builder with multi-platform support exists
if ! docker buildx inspect multiplatform-builder > /dev/null 2>&1; then
  echo ">> Creating buildx builder 'multiplatform-builder'..."
  docker buildx create --name multiplatform-builder --use
else
  docker buildx use multiplatform-builder
fi

docker buildx build \
  --platform linux/amd64,linux/arm64 \
  -t "${IMAGE}" \
  --push \
  .

echo ""
echo "=========================================="
echo " Image '${IMAGE}' built and pushed"
echo " (linux/amd64 + linux/arm64)"
echo "=========================================="
