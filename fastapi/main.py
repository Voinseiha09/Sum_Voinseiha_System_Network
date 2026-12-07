
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Message": "My Name is SUM VOINSEIHA ID: e20220198"}