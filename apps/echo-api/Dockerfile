FROM python:3.12-slim-trixie

RUN apt-get update \
    && apt-get install -y --no-install-recommends --only-upgrade \
        libssl3t64 openssl openssl-provider-legacy libzstd1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY src/server.py .
USER 10001:10001
EXPOSE 8080
CMD ["python", "-B", "-u", "server.py"]
