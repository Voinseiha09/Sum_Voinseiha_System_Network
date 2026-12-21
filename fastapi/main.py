import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware

from fastapi.status import (
    HTTP_201_CREATED,
    HTTP_202_ACCEPTED,
    HTTP_401_UNAUTHORIZED,
    HTTP_409_CONFLICT
)

from db import (
    create_table,
    create_user,
    delete_user,
    read_user,
    update_user,
    sign_up,
    sign_in
)


# Database startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    for attempt in range(10):
        try:
            await create_table()
            break
        except OSError:
            if attempt == 9:
                raise
            await asyncio.sleep(2)
    yield


# FastAPI application
app = FastAPI(lifespan=lifespan)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home
@app.get("/")
def read_root():
    return {"Message": "My Name is SUM VOINSEIHA ID: e20220198"}


# Create user
@app.post("/create_user")
async def create_user_endpoint(username: str, password: str):
    await create_user(username, password)
    return {"message": "created"}


# Read user
@app.post("/read_user")
async def read_user_endpoint():
    return await read_user()


# Update user
@app.post("/update_user")
async def update_user_endpoint(id: int, username: str, password: str):
    await update_user(id, username, password)
    return {"message": "updated"}


# Delete user
@app.post("/delete_user")
async def delete_user_endpoint(id: int):
    await delete_user(id)
    return {"message": "deleted"}


# Sign Up
@app.post("/sign_up")
async def _(username: str, password: str):
    result = await sign_up(username, password)

    if result == True:
        return Response(status_code=HTTP_201_CREATED)
    else:
        return Response(status_code=HTTP_409_CONFLICT)


# Sign In
@app.post("/sign_in")
async def _(username: str, password: str):
    result = await sign_in(username, password)

    if result == True:
        return Response(status_code=HTTP_202_ACCEPTED)
    else:
        return Response(status_code=HTTP_401_UNAUTHORIZED)