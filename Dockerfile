# ---- Runtime image (slim) ----
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

# System deps (mlock, performance + build tools)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 libopenblas0 tini curl \
    build-essential cmake pkg-config && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

# app
COPY app ./app

# create models dir (mounted at runtime)
RUN mkdir -p /models

EXPOSE 8000
ENTRYPOINT ["/usr/bin/tini", "--"]
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
