import pytest
import pytest_asyncio
import asyncio
from sqlalchemy import text
from core.database import engine

@pytest.mark.asyncio
async def test_db_conn():
    async with engine.connect() as conn:
        result = await conn.execute(text("SELECT version();"))
        version = result.scalar()
        assert version is not None
        print("Connected! " + version)
    

