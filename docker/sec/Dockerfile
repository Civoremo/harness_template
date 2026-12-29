FROM python:3.12-slim

RUN apt-get update \
  && apt-get install -y --no-install-recommends git \
  && rm -rf /var/lib/apt/lists/* \
  && pip install --no-cache-dir bandit==1.8.0

WORKDIR /src
COPY docker/sec/scan.py /gate/scan.py

ENTRYPOINT ["python", "/gate/scan.py"]
