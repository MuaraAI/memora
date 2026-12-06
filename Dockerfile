FROM ubuntu:24.04 AS builder

RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates gcc libc6-dev && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL https://raw.githubusercontent.com/MuaraAI/Mora/main/install.sh | sh
ENV PATH="/root/.mora/bin:/root/.local/bin:${PATH}"

WORKDIR /app
COPY mora.toml ./
COPY src ./src
RUN mora build --native --portable -o /usr/local/bin/memora

FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && rm -rf /var/lib/apt/lists/*
COPY --from=builder /usr/local/bin/memora /usr/local/bin/memora

RUN mkdir -p /data
VOLUME ["/data"]

ENV MEMORA_DB_PATH=/data/memora.db
ENV MEMORA_ADDR=0.0.0.0:8000
EXPOSE 8000 8001

ENTRYPOINT ["memora"]
CMD ["serve", "--addr", "0.0.0.0:8000"]
