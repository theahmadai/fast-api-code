from fastapi import FastAPI,Path,HTTPException,Query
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

@app.get("/sort")
def sort_by(sort:str = Query(...,description='The value are sorted.'),order:str = Query('asc',description='the values are order')):
     
     valid_fields = ['height','weight','bmi']

     if sort not in valid_fields:
          raise HTTPException(status_code=400,detail='no the field.')
     
     if order not in ['asc','desc']:
          raise HTTPException(status_code=400,detail='only select the asc and desc.')
      
     data = load_data()
     sort_con = True if order == 'desc' else False
     sorted_data = sorted(data.values(),key = lambda x: x.get(sort,0),reverse=sort_con)
     return sorted_data
     