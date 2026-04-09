import os

class MongoConfig:
    def __init__(self):
        self.uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
        self.db_name = "urban_intel"
        self.client = None
        self.db = None

    def connect(self):
        try:
            from pymongo import MongoClient
            self.client = MongoClient(self.uri)
            self.db = self.client[self.db_name]
            print(f"Connected to MongoDB '{self.db_name}' at {self.uri}")
        except Exception as e:
            print("MongoDB connection warning: ", str(e))
            print("Running in memory mode instead.")

db_config = MongoConfig()

def get_db():
    if not db_config.client:
        db_config.connect()
    return db_config.db
