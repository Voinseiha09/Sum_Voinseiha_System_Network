import os
import asyncpg
import hashlib
import asyncio
import hmac


# PostgreSQL database configuration
PROTOCOL = "postgresql"
USERNAME = os.getenv("DB_USER") or os.getenv("POSTGRES_USER", "admin")
PASSWORD = os.getenv("DB_PASSWORD") or os.getenv("POSTGRES_PASSWORD", "adminadmin")
HOST = os.getenv("DB_HOST", "localhost")
PORT = int(os.getenv("DB_PORT", "5432"))
DATABASE = os.getenv("DB_NAME") or os.getenv("POSTGRES_DB", "database")


POSTGRESQL_URL = f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"


# Create table
async def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        password VARCHAR(255) NOT NULL
    );

    CREATE UNIQUE INDEX IF NOT EXISTS idx_users_username
    ON users USING BTREE (username);

    ALTER TABLE users
    ALTER COLUMN password TYPE VARCHAR(255);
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

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = await asyncpg.connect(POSTGRESQL_URL)

    try:
        await conn.execute(sql, username, hashed_password)
        return True

    except asyncpg.UniqueViolationError:
        print("Username already exists.")
        return False

    finally:
        await conn.close()


# Read user
async def read_user():

    sql = """
    SELECT id, username FROM users ORDER BY id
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

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = await asyncpg.connect(POSTGRESQL_URL)

    try:
        result = await conn.execute(
            sql, username, hashed_password, id
        )
        return result == "UPDATE 1"

    except asyncpg.UniqueViolationError:
        print("Username already exists.")
        return False

    finally:
        await conn.close()


# Delete user
async def delete_user(id):

    sql = """
    DELETE FROM users WHERE id = $1
    """

    conn = await asyncpg.connect(POSTGRESQL_URL)

    try:
        result = await conn.execute(sql, id)
        return result == "DELETE 1"

    finally:
        await conn.close()


# Sign up
async def sign_up(username, password):

    result = None

    sql = """
    INSERT INTO users
    (username, password)
    VALUES ($1, $2)
    """

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = await asyncpg.connect(POSTGRESQL_URL)

    try:
        await conn.execute(sql, username, hashed_password)
        result = True

    except asyncpg.UniqueViolationError:
        print("Username already exists.")

    finally:
        await conn.close()

    if result is not None:
        return True
    else:
        return False


# Sign in
async def sign_in(username, password):

    result = None

    sql = """
    SELECT password FROM users
    WHERE username = $1
    """

    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    conn = await asyncpg.connect(POSTGRESQL_URL)

    try:
        result = await conn.fetchrow(sql, username)

    finally:
        await conn.close()

    if result is not None:
        return hmac.compare_digest(
            result["password"].encode(),
            hashed_password.encode()
        )
    else:
        return False


# Run database initialization
if __name__ == "__main__":

    async def main():

        await create_table()
        print("Database initialized successfully.")

        # Test Sign Up
        result = await sign_up("seiha", "123456")
        print("Sign Up:", result)

        # Test Sign In
        result = await sign_in("seiha", "123456")
        print("Sign In:", result)

        # Test incorrect password
        result = await sign_in("seiha", "wrongpassword")
        print("Wrong Password:", result)

        # Read all users
        users = await read_user()
        print("Users:", users)

    asyncio.run(main())

    