from fastapi import FastAPI,Path,Query,HTTPException
import json

app=FastAPI()

with open('D:\\AI_ML_practice\\FastAPI\\3.path&query\\data.json','r') as df:
    data=json.load(df)

for elem in data:
    print(elem)


@app.get(path="/things/{id}")
def print_data(id:int=Path(...,description="he is great")):
    return data[id]

@app.get(path="/test")
def practice_query(sortby:str=Query(...),order:str=Query("ASC",description="Order ASC or DESC")):
    if sortby in ['price','part_id']:
        data1=sorted(data,key= lambda x:x[sortby],reverse=not(order.upper()=='ASC'))
        return data1
    else:
        raise HTTPException(status_code=404,detail="Wrong input")
