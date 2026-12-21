from db import update_user
from fastapi import FastAPI
from db import *


app = FastAPI()


@app.post("/create_user")
async def _(username, password):
    await create_user(username, password)
    return "created"


@app.post("/read_user")
async def _():
    result = await read_user()
    return result


@app.post("/update_user")
async def _(id, username, password):
    await update_user(id, username, password)
    return "updated"


@app.post("/delete_user")
async def _(id):
    await delete_user(id)
    return "deleted"