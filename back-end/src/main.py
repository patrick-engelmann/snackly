from fastapi import FastAPI 
from foundation.database_connection import client

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/restaurants")
def get_restaurant():
    response = client.table("restaurant").select("*").execute()
    return response.data

@app.get("/orders")
def get_orders():
    response = client.table("orders").select("*").execute()
    return response.data
