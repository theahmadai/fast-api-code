from fastapi import FastAPI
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