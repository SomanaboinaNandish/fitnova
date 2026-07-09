import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

client = MongoClient(os.getenv("MONGODB_URI"))

db = client[os.getenv("DATABASE_NAME")]

sales_collection = db["sales_analysis"]

users_collection = db["users"]

feedback_collection = db["feedback"]