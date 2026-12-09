from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def welcome():
    return {"message": "Welcome to the FastAPI application!",
            "author": "Diveeth",
            "assignment": "Day 4 Assignment - FastAPI"}
    
@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello, {name}! Welcome to the FastAPI application.",
            "name": name}