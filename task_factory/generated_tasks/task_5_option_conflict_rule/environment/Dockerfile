FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace
RUN git clone https://github.com/pallets/click.git repo && cd repo && git checkout fd183b2ced1cb5857784fe7fb22f4982f671f098
WORKDIR /workspace/repo
RUN pip install --no-cache-dir -e . pytest
