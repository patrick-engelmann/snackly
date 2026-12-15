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

@app.get("/users")
def get_users():
    response = client.table("users").select("*").execute()
    return response.data

@app.get("/category")
def get_category():
    response = client.table("category").select("*").execute()
    return response.data

@app.get("/menu_item")
def get_menu_item():
    response = client.table("menu_item").select("*").execute()
    return response.data
