from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from typing import List,Optional,Dict
import json
app=FastAPI()
with open("data.json",'r') as f:
    data=json.load(f)
class golfer(BaseModel):
    name:str = Field(description="Name of The Golfer:",examples=['kartik'],default=...)
    country:str=Field(description="Country of the Golfer",examples=['United States'])
    age:int = Field(default=25,examples=[20],description="Age of the Golfer",ge=0)
    handicap:Optional[float]=Field(description="Handicap of golfer (Avg Score per round)",examples=[-2.3],default=None)
    turnedProfessional:int=Field(description="Birth Year of golfer",ge=1947)
    majorWins:int=Field(description="Total Major Wins of golfer",ge=0)
    worldRanking:int=Field(description="World Ranking of golfer",ge=0)
@app.get(path="/golfers/{id}")
def golfers(id:int):
    if 0<=id<len(data['golfers']):
        obje=golfer.model_validate(data['golfers'][id])
        return(obje.model_dump())
    else:
        return HTTPException(status_code=404,detail="Value out of range")