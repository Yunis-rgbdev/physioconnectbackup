from pymongo import MongoClient
from django.conf import settings

class MongoDBController:
    _instance = None

    def __new__(cls):
        if cls._insatance is None:
            cls._instanc = super(MongoDBController, cls).__new__(cls)

            mongo_config = settings.DATABASES.get('mongodb', {})

            mongo_uri = mongo_config.get('mongo_uri')
            mongo_db_name = mongo_config.get('mongo_db_name')

            if not mongo_uri: 
                raise ValueError("Missing 'mongo_uri' in DATABASES['mongodb'] settings.")

            if not mongo_db_name:
                raise ValueError("Missing 'mongo_db_name' in DATABASES['mongodb'] settings.")

            # Connect to MongoDB
            cls._instance.client = MongoClient(mongo_uri)
            cls._instance.db = cls._instance.client[mongo_db_name]

        return cls._instance
    
class DoctorCollection:
    def __init__(self):
        connection = MongoDBController()
        self.collection = connection.db['Doctors']
        
    def get_all_doctors(self):
        doctors_result = list(self.collection.find({}, {'_id': 0,}))
        return doctors_result
    
    def get_doctor_by_id(self, code):
        doctor_result = self.collection.find_one({'national_code': code}, {'_id': 0,})
        return doctor_result
    
