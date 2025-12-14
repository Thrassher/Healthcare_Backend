#  Healthcare Backend – Django REST API

This project is a backend system for a healthcare application built using **Django**, **Django REST Framework**, **JWT Authentication**, and **PostgreSQL**.

---

##  Features

- User Registration & Login (JWT Authentication)
- Patient Management (CRUD)
- Doctor Management (CRUD)
- Patient–Doctor Mapping
- Secure APIs using JWT
- PostgreSQL as Database
- Tested using Postman

---

##  Tech Stack

- Python
- Django
- Django REST Framework
- PostgreSQL
- JWT (SimpleJWT)
- Postman

---

##  Authentication APIs

| Method | Endpoint |
|------|---------|
| POST | `/api/auth/register/` |
| POST | `/api/auth/login/` |

---

## Patient APIs

| Method | Endpoint |
|------|---------|
| POST | `/api/patients/` |
| GET | `/api/patients/` |
| GET | `/api/patients/<id>/` |
| PUT | `/api/patients/<id>/` |
| DELETE | `/api/patients/<id>/` |

---

##  Doctor APIs

| Method | Endpoint |
|------|---------|
| POST | `/api/doctors/` |
| GET | `/api/doctors/` |
| GET | `/api/doctors/<id>/` |
| PUT | `/api/doctors/<id>/` |
| DELETE | `/api/doctors/<id>/` |

---

##  Patient–Doctor Mapping APIs

| Method | Endpoint |
|------|---------|
| POST | `/api/mappings/` |
| GET | `/api/mappings/` |
| GET | `/api/mappings/<patient_id>/` |
| DELETE | `/api/mappings/<id>/` |

---

##  Testing

All APIs were tested using **Postman** with JWT Bearer Tokens.

---

##  Setup Instructions

```bash
git clone <repo-url>
cd healthcare_backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
