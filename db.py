import asyncpg
from config import DB_USER, DB_PASSWORD, DB_NAME, DB_HOST


async def connect_db():
    return await asyncpg.connect(
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        host=DB_HOST
    )
