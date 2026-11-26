from fastapi import FastAPI,Path,HTTPException
import json
app = FastAPI()
# fetch the datat from the json file format
def load_data():
    with open('data.json','r') as f:
            data = json.load(f)
    return data

@app.get("/")
def hello():
    return {'message':'The patient repost'}
@app.get("/view")
def view():
    data = load_data()
    return data

@app.get("/path/{id}")
def patient_id(id:str =Path(...,description='Enter you Patient ID:',example='P003')):
    data = load_data()
    if id in data:
         return data[id]
    raise HTTPException (status_code = 404,detail = 'patient not found.')