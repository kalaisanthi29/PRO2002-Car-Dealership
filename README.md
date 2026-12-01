# PRO2002 - Project Assignment 

## 1 Project Overview/Description

#### 1.1 Project file structure
```
* = Not included in commits or on github.
PRO2002-Car-Dealership/
├── gitignore
├── app.py
├── pytest.ini
├── README.md
├── requirements.txt
└── car_dealership_api/
    ├── auth/
    │   ├── __init__.py
    │   ├── firebase_config.json*
    │   ├── firebase_data_access.py
    │   ├── firebase_token_auth.py
    │   └── ServiceAccountKey.json*
    ├── data/
    │   ├── __init__.py
    |   ├── car_data_access.py
    │   ├── db.py
    |   ├── dealership.db*
    │   ├── reservation_data_access.py
    │   └── schema.sql
    │   └── user_data_access.py
    ├── models/
    │   ├── __init__.py
    │   ├── car.py
    │   ├── registration_factory.py
    │   ├── reservation.py
    │   └── users.py
    ├── routes/
    │   ├── __init__.py
    │   ├── car_routes.py
    │   └── user_routes.py
    ├── services/
    |   ├── __init__.py
    |   ├── car_service.py
    |   └── user_registration_service.py
    ├── types/
    |   ├── __init__.py
    |   └── roles.py
    └── __init__.py
└── testing/
    ├── integration/
    │   ├── __init__.py
    │   └─ data/
    |   |  └── __init__.py
    │   └─ routes/
    |   |  ├── __init__.py
    |   |  └── test_registration_endpoint.py
    │   └── db_test_helper.py
    ├── unit/
    │   ├── __init__.py
    │   └─ models/
    |   |  └── __init__.py
    │   └─ services/
    |      ├── __init__.py
    |      └── test_car_service.py
    └────────────────────────    
```

## Setup and run instructions

### Setup and run instructions database
1. Open terminal in VS Code and copy code
```
cd car_dealership_api\data\
```
2. In terminal copy code and run to create database
```
sqlite3 dealership.db < schema.sql
```
3. In terminal test database
```
sqlite3 dealership.db "SELECT * FROM users"
```
## Environment Configuration

## API Usage

## Limitations

## Future work
