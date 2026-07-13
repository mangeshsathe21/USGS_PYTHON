import asyncio
from sqlalchemy import text
from core.database import engine

async def testdb_conn():
    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("SELECT version();"))
            print("Connected!")
            print(result.scalar())
    except Exception as e:
        print("Failed Conn")
        print(e)


if __name__ == "__main__":
    asyncio.run(testdb_conn())