from fastapi import FastAPI,Path,HTTPException
app=FastAPI()
import json

@app.get(path="/")
def rupal():
    return {'name':'Tricity Golf','location':'Chandigarh'}
@app.get(path="/about")
def kartik():
    return {'name of developer': 'Kartik Rupal', 'Age':21}



@app.get(path="/golfer/{id}")
def golfer_data(id:int = Path(...,description="ID of Golfer",ge=0,example=2)):
    with open(file='data.json',mode='r') as f:
        data=json.load(f)
    if 1<= id <= len(data['golfers']):
        return data['golfers'][id-1]
    raise HTTPException(status_code=404,detail="Id not available")  
