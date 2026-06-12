import os
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator
from contextlib import asynccontextmanager
import redis.asyncio as redis

from app.api import ping, health
from app.db import engine, metadata, database

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Connect to DB
    await database.connect()
    # Connect to Redis
    app.state.redis = await redis.from_url(REDIS_URL)
    yield
    # Disconnect
    await app.state.redis.close()
    await database.disconnect()

metadata.create_all(engine)

app = FastAPI(lifespan=lifespan)
Instrumentator().instrument(app).expose(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["DELETE", "GET", "POST", "PUT"],
    allow_headers=["*"],
)

# Include your routers
app.include_router(ping.router)
app.include_router(health.router, prefix="/api/v1/health", tags=["health"])
