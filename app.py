from flask import Flask
from dotenv import load_dotenv
from pymongo import MongoClient
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGO_URI)
db = client["DB_NAME"]

income_collection = db["income"]
outgoings_collection = db["outgoings"]

# Income routes
# add
# view
# edit
# delete

# Outgoing routes 
# add
# view
# edit
# delete

# Budget routes 
# monthly
# weekly

# Analysis routes
# spending
# recommendations 

# Dashboard

if __name__ == '__main__':
    app.run