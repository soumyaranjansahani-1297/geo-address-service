# Geo Address Service

This project is a lightweight FastAPI-based address management service built as part of a technical assessment.

The application allows users to create, update, delete, and retrieve address records along with geographical coordinates. It also supports searching nearby addresses based on latitude, longitude, and distance.

---

## Tech Stack

- Python 3
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn

---

## Features Implemented

- Create new address records
- Update existing addresses
- Delete addresses
- Fetch all saved addresses
- Find nearby addresses using coordinate distance calculation
- Request validation using Pydantic
- SQLite database integration
- Swagger API documentation
- Basic logging support

---

## Project Structure

```text
geo_address_service/
│
├── service_app/
│   ├── __init__.py
│   ├── api_routes.py
│   ├── db_setup.py
│   ├── entity_models.py
│   ├── geo_utils.py
│   ├── request_schemas.py
│   └── server.py
│
├── requirements.txt
├── README.md
└── .gitignore