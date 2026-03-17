from fastapi import FastAPI

app=FastAPI()

import json

def load_data():  # returns data of the JSON file
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data
@app.get("/")# root endpoint get request
def read_root():
    return {"Hello": "Patient Management Api"}

@app.get("/about")
def about():
    return {"About": "A fully functioanl api to manage your patient records"}


@app.get("/views")
def view():
    data=load_data()
    
    return data