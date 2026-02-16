from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

candidates_db = []
current_id = 1

def health(request):
    return JsonResponse({"status": "OK"})

@csrf_exempt
def add_candidate(request):
    global current_id

    if request.method == "POST":
        data = json.loads(request.body)

        candidate = {
            "id": current_id,
            "full_name": data["full_name"],
            "dob": data["dob"],
            "contact_number": data["contact_number"],
            "contact_address": data["contact_address"],
            "education": data["education"],
            "graduation_year": data["graduation_year"],
            "years_of_experience": data["years_of_experience"],
            "skill_set": data["skill_set"]
        }

        candidates_db.append(candidate)
        current_id += 1

        return JsonResponse({"message": "Candidate added", "id": candidate["id"]})

    return JsonResponse({"error": "Only POST allowed"})

def list_candidates(request):
    if request.method == "GET":
        return JsonResponse(candidates_db, safe=False)

    return JsonResponse({"error": "Only GET allowed"})

def get_candidate(request, id):
    if request.method == "GET":
        for c in candidates_db:
            if c["id"] == id:
                return JsonResponse(c)

        return JsonResponse({"error": "Candidate not found"})

    return JsonResponse({"error": "Only GET allowed"})

@csrf_exempt
def delete_candidate(request, id):
    if request.method == "DELETE":
        for c in candidates_db:
            if c["id"] == id:
                candidates_db.remove(c)
                return JsonResponse({"message": "Deleted"})

        return JsonResponse({"error": "Candidate not found"})

    return JsonResponse({"error": "Only DELETE allowed"})