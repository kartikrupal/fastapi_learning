from fastapi import FastAPI,Path,HTTPException
import json
import os
from pydantic import BaseModel
app=FastAPI()

#   {
#     "id": 1,
#     "title": "The Silent Patient",
#     "author": "Alex Michaelides",
#     "published_year": 2019,
#     "genre": "Thriller",
#     "price": 14.99,
#     "in_stock": true
#   },

class movie(BaseModel):
    id: int
    title:str
    author:str
    published_year:int
    genre:str
    price:int
    in_stock:bool

def save_data(data):
    with open(file=r"D:\AI_ML_practice\FastAPI\4.practice\data2.json",mode='w') as f:
        json.dump(data,f)


@app.post(path="/create")
def insert(mov:movie):
    with open(file=r"D:\AI_ML_practice\FastAPI\4.practice\data2.json",mode='r') as rt:
        data=json.load(rt)
    for item in data:
        if item.get("id")==mov.id:
            raise HTTPException(status_code=400,detail="Data Exists")
    else:
        data.append(mov.model_dump())
        save_data(data=data)
        return "added data"




@app.get(path='/detail/{i}')
def main(i : int = Path(title="ID of data",ge=1)):
    with open(file=r"D:\AI_ML_practice\FastAPI\4.practice\data2.json",mode='r') as rt:
        data=json.load(rt)
    if i<len(data):
        return data[i-1]
    else:
        raise HTTPException(status_code=400,detail="input Small value")