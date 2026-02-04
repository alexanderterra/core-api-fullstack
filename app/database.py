from sqlalchemy import create_engine
from pymongo import MongoClient

MYSQL_URL = "mysql+pymysql://user:pass@db/app"
engine = create_engine(MYSQL_URL)

mongo = MongoClient("mongodb://mongo:27017")
mongo_db = mongo.logs
