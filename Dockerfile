FROM python:3.11-slim

# Install utilities: bash, curl, wget, netcat
RUN apt-get update && apt-get install -y --no-install-recommends \
      bash curl wget netcat-openbsd unzip ca-certificates \
  && apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /akoflow-wfa-shared

# Copy all ETL step scripts into the AkoFlow shared directory
COPY app/ /akoflow-wfa-shared/
RUN chmod 777 -R /akoflow-wfa-shared && chown -R 1000:1000 /akoflow-wfa-shared && ls -la /akoflow-wfa-shared
RUN mkdir -p /data && chmod 777 -R /data && chown -R 1000:1000 /data && ls -la /data

# Copy input dataset
COPY input_dataset/ /akoflow-wfa-shared/input_dataset/

CMD ["python", "--version"]
