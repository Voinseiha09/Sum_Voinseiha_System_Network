from contextlib import asynccontextmanager

from fastapi import FastAPI

from db import create_table, create_user, delete_user, read_user, update_user


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_table()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
def read_root():
    return {"Message": "My Name is SUM VOINSEIHA ID: e20220198"}


@app.post("/create_user")
async def create_user_endpoint(username: str, password: str):
    await create_user(username, password)
    return {"message": "created"}


@app.post("/read_user")
async def read_user_endpoint():
    return await read_user()


@app.post("/update_user")
async def update_user_endpoint(id: int, username: str, password: str):
    await update_user(id, username, password)
    return {"message": "updated"}


@app.post("/delete_user")
async def delete_user_endpoint(id: int):
    await delete_user(id)
    return {"message": "deleted"}
