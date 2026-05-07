# Geo Address Service

A simple FastAPI application to manage address records with geographical coordinates.

---

# Features

- Create Address
- Update Address
- Delete Address
- Fetch All Addresses
- Find Nearby Addresses
- SQLite Database
- Input Validation
- Logging
- Swagger Documentation

---

# Project Setup

## Step 1: Clone Repository

```bash
git clone <repository_link>
```

---

## Step 2: Move into Project

```bash
cd geo_address_service
```cd

---

## Step 3: Create Virtual Environment

```bash
python -m venv venv
```

---

## Step 4: Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 6: Run Application

```bash
uvicorn service_app.server:app --reload
```

---

# Swagger Documentation

Open:

```text
http://127.0.0.1:8000/docs
```

---

# Sample Request Payload

```json
{
  "full_name": "Rahul Sharma",
  "city": "Bangalore",
  "latitude": 12.9716,
  "longitude": 77.5946
}
```

---

# Nearby Address API Example

```text
GET /nearby-addresses?latitude=12.9716&longitude=77.5946&distance_km=10
```

---

# Why SQLite?

SQLite is lightweight and requires minimal setup, making it suitable for small FastAPI services and local development.

---

# Distance Calculation

The application uses the Haversine Formula to calculate the geographical distance between two coordinate points.