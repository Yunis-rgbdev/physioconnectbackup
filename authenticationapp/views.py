from django.http import JsonResponse, HttpResponse
import json
import logging
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .mongodb_controller import DoctorCollection
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password

logging.basicConfig(level=logging.INFO)

def register_patient(request):
    
    if request.method != "POST":
        return JsonResponse({"success": False, "message": "Only POST requests are allowed"}, status=405)
        
    try:
        data = json.loads(request.body.decode("utf-8"))
        national_code = data.get("national_code")
        password = data.get("password")
        name = data.get("name")
        age = data.get("age")
        phone_number = data.get("phone_number")
        gender = data.get("gender")

        
        if not national_code or not password:
            return JsonResponse({"success": False, "message": "ID and Password are required"}, status=400)
        
        if User.objects.filter(nayional_code=national_code).exists():
            return JsonResponse({"success": False, "message": "User already exists"}, status=400)
        
        User.objects.create_user(national_code=national_code, password=password, name=name, age=age, phone_number=phone_number, gender=gender)

        return JsonResponse({"success": True, "message": "User registered successfully"}, status=201)
    except json.JSONDecodeError:
        return JsonResponse({"success": False, "message": "Invalid JSON"}, status=400)
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

def login_patient(request):
    
    if request.method != "POST":
        return JsonResponse({"success": False, "message": "Only POST requests are allowed"}, status=405)
    
    try:
        recieved_creds = json.loads(request.body.decode("utf-8"))
        _code_from_creds = recieved_creds.get("id_number")
        _pass_from_creds = recieved_creds.get("password")


        if not _code_from_creds or not _pass_from_creds:
            return JsonResponse({
                "success": False,
                "message": "Both ID and Password are required to login!"
            }, status = 400)
        
        patient = authenticate(national_code=_code_from_creds, password=_pass_from_creds)
        

        if patient is not None:
            return JsonResponse({"success": True, "message": "Login successful"})
        else:
            return JsonResponse({"success": False, "message": "Invalid credentials"}, status=401)
    except json.JSONDecodeError:
        return JsonResponse({"success": False, "message": "Invalid JSON"}, status=400)
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)

def register_doctor(request):
    try:
        recieved_data = json.loads(request.body.decode("utf-8"))
        _id_ = recieved_data.get("id_number")
        _password_ = recieved_data.get("password")
        _name_ = recieved_data.get("name")
        _email_ = recieved_data.get("email")
        _phone_number_ = recieved_data.get("phone_number")

        if not _id_ or not _password_ or not _name_ or not _phone_number_:
            return JsonResponse({"Missing id or name or password or phone number"})
        
        hash_pass = make_password(_password_)

        new_doctor = {
            "national_code": _id_,
            "password": hash_pass,
            "name": _name_,
            "email": _email_,
            "phone_number": _phone_number_,
        }

        DoctorCollection.add_doctor(new_doctor)

        return JsonResponse({'message': 'Doctor registered successfully.'})
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
    
def login_doctor(request):

    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid request method'}, status=405)

    try:
        recieved_creds = json.loads(request.body.decode("utf-8"))
        _code_creds = recieved_creds.get("national_code")
        _pass_creds = recieved_creds.get("password")

        if not _code_creds or not _pass_creds:
            JsonResponse({"success": False, "message": "Missing code or password"})

        doctor = DoctorCollection.get_doctor_by_code(_code_creds)
        if doctor:
            _doctors_stored_hsah = doctor["password"]
            if check_password(_pass_creds, _doctors_stored_hsah):
                JsonResponse({"success": True, "message": "doctor successfully logged in"})
            else:
                JsonResponse({"success": False, "message": "id or password was wrong"})
        else:
            JsonResponse({"success": True, "message": "ID or Paswword was wrong"})
    except json.JSONDecodeError:
        return JsonResponse({
            "success": False,
            "message": str(e)
        }, status=500),
    except Exception as e:
        return JsonResponse({
            "success": False,
            "message": str(e)
        }, status=500)









# new patient registration method using FHIR modeling standards in PostgreSQL


            