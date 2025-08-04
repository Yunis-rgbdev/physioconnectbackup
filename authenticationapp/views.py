from django.http import JsonResponse, HttpResponse
from pymongo import MongoClient
import json
import logging

logging.basicConfig(level=logging.INFO)

client = MongoClient("mongodb://127.0.0.1:27017")
db = client["physioconnect"]
patients_collec = db["patients"]

def register_user(request):
    
    logging.info("checking request method")
    if request.method != "POST":
        logging.warning("not a POST method")
        return JsonResponse({"success": False, "message": "Only POST requests are allowed"}, status=405),
    else:
        logging.info("method allowed")

    logging.debug("Parsing retrieved data to JSON")
    try:
        data = json.loads(request.body.decode("utf-8"))
        id_number = data.get("id_number")
        password = data.get("password")
        name = data.get("name")
        age = data.get("age")
        phone_number = data.get("phone_number")
        gender = data.get("gender")
        extra_info = data.get("extra_info")

        logging.debug("validating retrieved data")
        if not id_number or not password:
            logging.info("retrieved data is not valid")
            return JsonResponse({"success": False, "message": "ID and Password are required"}, status=400)
        else:
            logging.info("retrieved data is valid")

        logging.debug("checking if the user already exists")
        if patients_collec.find_one({"id_number": id_number}):
            return JsonResponse({"success": False, "message": "User already exists"}, status=400)
        else: 
            logging.warning("the user already exists")

        logging.info("adding user to the database")
        user_data = {
            "id_number": id_number,
            "password": password,
            "name": name,
            "age": age,
            "gender": gender,
            "phone_number": phone_number,
            "extra_info": extra_info,
            "isActive": False,
        }
        patients_collec.insert_one(user_data)

        return JsonResponse({"success": True, "message": "User registered successfully"}, status=201)
    except json.JSONDecodeError:
        return JsonResponse({"success": False, "message": "Invalid JSON data"}, status=400)

