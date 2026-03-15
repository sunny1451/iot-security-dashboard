from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["iot_security"]

def store_alert(message):

    alert = {
        "alert": message
    }

    db.alerts.insert_one(alert)
