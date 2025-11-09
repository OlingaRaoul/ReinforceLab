FROM python:3.10-slim


WORKDIR /app


# system deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential git curl && \
    rm -rf /var/lib/apt/lists/*


COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt


COPY src ./src
COPY configs ./configs
COPY README.md ./


ENV PYTHONPATH=/app


CMD ["python", "-m", "src.api.server"]