from fastapi import FastAPI,HTTPException
import json
app=FastAPI()

with open(file=r"D:\AI_ML_practice\FastAPI\5.revesion\data.json",mode='r') as f:
    data=json.load(f)

@app.get(path="/driver/name/{driver_name}")
def driver_name(driver_name:str):
    for elem in data['drivers']:
        if elem['name'].lower()==driver_name.lower():
            return elem
    raise HTTPException(status_code=404,detail="Not Found name")

@app.get(path="/driver/number/{driver_no}")
def driver_number(driver_no:int):
    for elem in data['drivers']:
        if elem['number']==driver_no:
            return elem
    raise HTTPException(status_code=404,detail="Not Found name")

@app.get(path="/team/{team_name}")
def get_team(team_name:str):
    for elem in data['teams']:
        if elem['name'].lower()==team_name.lower():
            return elem
    raise HTTPException(status_code=404,detail="Team Not Found")
# GET /calculator/add/{a}/{b}


@app.get(path="/calculator/add/{a}/{b}")
def calculate_add(a:int,b:int):
    temp={
    "first number":a,
    "second number":b,
    "category":"addition",
    "result":a+b
    }

    return temp
@app.get(path="/calculator/subtraction/{a}/{b}")
def calculate_subtraction(a:int,b:int):
    temp={
    "first number":a,
    "second number":b,
    "category":"Subtraction",
    "result":a-b
    }

    return temp
@app.get(path="/calculator/multiplication/{a}/{b}")
def calculate_multiplication(a:int,b:int):
    temp={
    "first number":a,
    "second number":b,
    "category":"Multiplication",
    "result":a*b
    }

    return temp
@app.get(path="/calculator/division/{a}/{b}")
def calculate_division(a:int,b:int):
    if b==0:
        raise HTTPException(status_code=400,detail="Divide by zero")
    temp={
    "first number":a,
    "second number":b,
    "category":"Division",
    "result":a/b
    }

    return temp

@app.get(path="/telemetry")
def get_telemetry(driver:str,lap:int):
    for elem in data['telemetry']:
        if elem['driver'].lower()==driver.lower() and elem['lap']==lap:
            return elem
    raise HTTPException(status_code=404,detail=f"Telemetry not found for driver '{driver}' on lap {lap}")

@app.get(path="/weather")
def get_weather(city:str):
    for elem in data['weather']:
        if elem['city'].lower()==city.lower():
            return elem
    raise HTTPException(status_code=404,detail=f"{city} weather detail not found") 
