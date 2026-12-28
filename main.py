from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()

Mongo_URI = os.getenv("Mongo_URI")
client = AsyncIOMotorClient(Mongo_URI)
db = client["Testing"]
testdata = db["Testing_coll"]

app = FastAPI()

class Testdata(BaseModel):
    name:str
    phone:int
    city:str
    course:str
    

@app.post("/test/insert")
async def insert_data(data:Testdata):
    result = await testdata.insert_one(data.dict())
    return str(result.inserted_id)

def data_helper(doc):
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

@app.get("/test/getdata")
async def get_data():
    items = []
    cursor = testdata.find({})
    async for document in cursor:
        items.append(data_helper(document))
    return items
      

@app.get("/test/showdata")
async def show_data():
    items = []
    cursor = testdata.find({})
    async for document in cursor:
        items.append(data_helper(document))
    return items    
    
    

