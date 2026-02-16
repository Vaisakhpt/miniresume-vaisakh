# Mini Resume Collector API

Backend API built using Django.

## Python Version
Python 3.11

## Setup Instructions

1. Create virtual environment

python -m venv myvenv

2. Activate environment

Windows:
myvenv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

4. Run migrations

python manage.py migrate

5. Start server

python manage.py runserver

## API Endpoints

### Health Check
GET /api/health/

Response:
{"status":"OK"}

### Add Candidate
POST /api/add/

Sample JSON:
{
"full_name":"Vaisakh",
"dob":"2003-01-01",
"contact_number":"9999999999",
"contact_address":"Kozhikode",
"education":"BTech",
"graduation_year":2025,
"years_of_experience":0,
"skill_set":"Python,Django"
}

### List Candidates
GET /api/list/

Returns all candidates.