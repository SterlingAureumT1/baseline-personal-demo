FROM python:3.12-slim-trixie

RUN apt-get update \
    && apt-get install -y --no-install-recommends --only-upgrade \
        libc-bin libc6 \
        libssl3t64 openssl openssl-provider-legacy libzstd1 \
    && dpkg-query -W libc-bin libc6 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
RUN --mount=type=bind,target=/app python -B -m unittest discover -s tests -v
COPY src/server.py .
USER 10001:10001
EXPOSE 8080
CMD ["python", "-B", "-u", "server.py"]
