import os
import django
from django.conf import settings
import pymongo

# Setup Django environment to access settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'students_management.settings')
django.setup()

def init_mongo():
    print("Initializing MongoDB connection...")
    
    # Get config from settings.py
    if not hasattr(settings, 'MONGODB_SETTINGS'):
        print("Error: MONGODB_SETTINGS not found in settings.py")
        return

    mongo_conf = settings.MONGODB_SETTINGS
    
    try:
        # Connect
        client = pymongo.MongoClient(
            host=mongo_conf['host'],
            port=mongo_conf['port']
        )
        
        db_name = mongo_conf['db_name']
        db = client[db_name]
        
        # MongoDB creates databases lazily. It won't show up until it has data.
        # We will create a 'system_log' collection and insert a record.
        col_name = 'system_log'
        collection = db[col_name]
        
        doc = {
            "event": "Database Initialization",
            "status": "Connected", 
            "message": "This document ensures the database is visible in Compass."
        }
        
        result = collection.insert_one(doc)
        
        print(f"SUCCESS: Connected to MongoDB at {mongo_conf['host']}:{mongo_conf['port']}")
        print(f"Database Created: '{db_name}'")
        print(f"Inserted test document ID: {result.inserted_id}")
        print(">> Check MongoDB Compass now. You may need to click the refresh button (circular arrow) next to 'Databases'.")
        
    except Exception as e:
        print(f"FAILURE: Could not connect to MongoDB. Error: {e}")

if __name__ == '__main__':
    init_mongo()
