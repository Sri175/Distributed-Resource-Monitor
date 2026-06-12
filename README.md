# Distributed Resource Health Monitor

This project is a high-throughput, low-latency Distributed Resource Health Monitor built with FastAPI, Redis, PostgreSQL, and Prometheus/Grafana for observability.

## Architecture

- **FastAPI**: Asynchronous web framework for handling API requests.
- **Redis (asyncio)**: Used for extremely fast caching of the latest server status.
- **PostgreSQL**: Used for persistent, historical tracking of server health data.
- **Prometheus & Grafana**: Used to scrape metrics and visualize system performance and API usage.

## Features

- `POST /api/v1/health`: Caches the latest incoming health data into Redis and logs the history into PostgreSQL.
- `GET /api/v1/health/{server_id}`: Retrieves the latest health data. Queries Redis first for low latency, falling back to PostgreSQL if the cache has expired or is missing.

## Getting Started

### Run Locally using Docker

1. Ensure Docker and Docker Compose are installed.
2. Clone this repository and `cd` into it.
3. Start the stack:
   ```bash
   docker-compose up -d --build
   ```
4. Access the API at `http://localhost:8002/docs` (Swagger UI).
5. Access Grafana at `http://localhost:3000`.
