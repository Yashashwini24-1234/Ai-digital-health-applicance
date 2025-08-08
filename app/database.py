from pymongo import MongoClient

def get_db_collection():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["health_db"]
    collection = db["patients"]
    return collection
