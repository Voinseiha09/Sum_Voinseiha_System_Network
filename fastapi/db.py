import os

import asyncpg

PROTOCOL = os.environ.get("DB_PROTOCOL", "postgresql")
USERNAME = os.environ.get("DB_USER", "admin")
PASSWORD = os.environ.get("DB_PASSWORD", "adminadmin")
HOST = os.environ.get("DB_HOST", "localhost")
PORT = int(os.environ.get("DB_PORT", 5432))
DATABASE = os.environ.get("DB_NAME", "database")

POSTGRESQL_URL = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"


# Create table
async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(50) NOT NULL
    )
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql)
    finally:
        await conn.close()


# Create user
async def create_user(username, password):
    sql = """
    INSERT INTO users (username, password)
    VALUES ($1, $2)
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql, username, password)
    finally:
        await conn.close()


# Read user
async def read_user():
    sql = """
    SELECT * FROM users ORDER BY id
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        result = await conn.fetch(sql)
        return [dict(row) for row in result]
    finally:
        await conn.close()


# Update user
async def update_user(id, username, password):
    sql = """
    UPDATE users
    SET username = $1, password = $2
    WHERE id = $3
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql, username, password, id)
    finally:
        await conn.close()


# Delete user
async def delete_user(id):
    sql = """
    DELETE FROM users WHERE id = $1
    """
    conn = await asyncpg.connect(POSTGRESQL_URL)
    try:
        await conn.execute(sql, id)
    finally:
        await conn.close()


if __name__ == "__main__":
    import asyncio

    asyncio.run(create_table())
    print("success")
