import json
from fastapi import APIRouter, Request, HTTPException
from app.db import database, server_health, ServerHealthSchema
from datetime import datetime

router = APIRouter()

@router.post("/")
async def create_health_status(payload: ServerHealthSchema, request: Request):
    redis_client = request.app.state.redis
    # Cache to redis
    cache_key = f"server_health:{payload.server_id}"
    cache_data = {
        "server_id": payload.server_id,
        "cpu_usage": payload.cpu_usage,
        "memory_usage": payload.memory_usage,
        "timestamp": datetime.utcnow().isoformat()
    }
    await redis_client.set(cache_key, json.dumps(cache_data))
    
    # Insert to DB
    query = server_health.insert().values(
        server_id=payload.server_id,
        cpu_usage=payload.cpu_usage,
        memory_usage=payload.memory_usage
    )
    record_id = await database.execute(query)
    
    return {"id": record_id, "cached": True, **payload.model_dump()}

@router.get("/{server_id}")
async def get_health_status(server_id: str, request: Request):
    redis_client = request.app.state.redis
    cache_key = f"server_health:{server_id}"
    
    # Try Redis first
    cached_data = await redis_client.get(cache_key)
    if cached_data:
        return json.loads(cached_data)
        
    # Fallback to DB
    query = server_health.select().where(server_health.c.server_id == server_id).order_by(server_health.c.timestamp.desc())
    result = await database.fetch_one(query)
    if not result:
        raise HTTPException(status_code=404, detail="Server health data not found")
        
    return {
        "server_id": result.server_id,
        "cpu_usage": result.cpu_usage,
        "memory_usage": result.memory_usage,
        "timestamp": result.timestamp.isoformat()
    }
