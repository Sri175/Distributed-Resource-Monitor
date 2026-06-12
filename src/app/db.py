import os
from sqlalchemy import (Column, Integer, String, Float, Table, create_engine, MetaData, DateTime)
from dotenv import load_dotenv
from databases import Database
from datetime import datetime as dt
from pydantic import BaseModel

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://hello_fastapi:hello_fastapi@db/hello_fastapi_dev")

engine = create_engine(DATABASE_URL)
metadata = MetaData()

server_health = Table(
    "server_health",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("server_id", String, index=True, nullable=False),
    Column("cpu_usage", Float, nullable=False),
    Column("memory_usage", Float, nullable=False),
    Column("timestamp", DateTime, default=dt.utcnow)
)

database = Database(DATABASE_URL)

class ServerHealthSchema(BaseModel):
    server_id: str
    cpu_usage: float
    memory_usage: float

class ServerHealthDB(ServerHealthSchema):
    id: int
    timestamp: dt

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "server_id": "server-1234",
                "cpu_usage": 45.5,
                "memory_usage": 60.2,
            }
        }