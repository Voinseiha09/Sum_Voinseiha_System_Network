
import asyncpg

PROTOCOL = "postgresql"

USERNAME = "admin"
PASSWORD = "adminadmin"

HOST = "localhost" 
PORT = "5432"
DATABASE = "database"

POSTGRES_URL = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"


async def connection():
    conn = await asyncpg.connect(POSTGRES_URL)
    print(conn)

#create table
async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(50) NOT NULL
    )
    """
    conn = await asyncpg.connect(POSTGRES_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()

    async def create_user():
      ...
    async def read_user():
        ...
   


if __name__ == "__main__":
    import asyncio
    asyncio.run(connection())
