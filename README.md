# PRO2002 - Project Assignment Car Dealership Backend System
For our assignment we have chosen to build the API-based backend system for the car dealership. 
The systems functionality is listed in section 1 Project Overview, alongside the architectural decisions.

## 1 Project Overview/Description

#### 1.1 The systems functionalists

#### 1.2 Architectural decisions

#### 1.3 Project file structure
```
* = Not included in commits or on github.
PRO2002-Car-Dealership/
├── gitignore
├── app.py
├── Dockerfile
├── pytest.ini
├── README.md
├── requirements.txt
└── car_dealership_api/
    ├── auth/
    │   ├── __init__.py
    │   ├── firebase_config.json*
    │   ├── firebase_data_access.py
    │   ├── firebase_token_auth.py
    │   ├── ServiceAccountKey.json*
    │   └── set_system_role.py
    ├── data/
    │   ├── __init__.py
    |   ├── car_data_access.py
    │   ├── db.py
    |   ├── dealership.db*
    │   ├── reservation_data_access.py
    │   ├── schema.sql
    │   └── user_data_access.py
    ├── models/
    │   ├── __init__.py
    │   ├── car.py
    │   ├── registration_factory.py
    │   ├── reservation.py
    │   └── users.py
    ├── routes/
    │   ├── __init__.py
    │   ├── authentication_decorator.py
    │   ├── car_routes.py
    │   └── user_routes.py
    ├── services/
    |   ├── __init__.py
    |   ├── car_availability_observer.py    
    |   ├── car_service.py
    |   ├── reservation_service.py
    |   └── user_registration_service.py
    ├── types/
    |   ├── __init__.py
    |   └── roles.py
    └── __init__.py
└── testing/
    ├── integration/
    │   ├── __init__.py
    │   ├── auth/
    |   |   ├── test_set_role_in_firebase_and_db.py
    |   |   └── __init__.py
    │   ├── data/
    |   |   └── __init__.py
    │   ├── routes/
    |   |   ├── __init__.py
    |   |   └── test_registration_endpoint.py
    │   └── db_test_helper.py
    ├── unit/
    │   ├── __init__.py
    │   ├── models/
    |   |   ├──test_reservation.py
    |   |   ├──test_users_model.py
    |   |   └── __init__.py
    │   └─ services/
    |      ├── __init__.py
    |      ├── test_car_availability_observer.py
    |      ├── test_car_service.py
    |      └── test_reservation_service.py
    └────────────────────────    
```

## 2 Setup and run instructions
This section contains information how to set up the project in order for the system to work.

### 2.1 Firebase set up
1. First go to firebase console and create a new project
2. In firebase go to Product categories-> Security-> Authentication
3. Enable the Firebase Authentication and choose sign-in method Email and password
4. In Project settings under service accounts, generate a private key for the admin SDK. Save the ServiceAccountKey.json in the folder auth.
5. In project settings create a new web app. Create a new file called firebase_config.json and place into the folder auth. Copy the value generated form the new web app into the new file

### 2.2 Docker set up

### Setup and run instructions database
1. Open terminal in VS Code and copy code
```
cd car_dealership_api\data\
```
1. In terminal copy code and run to create database
```
sqlite3 dealership.db < schema.sql
```
1. In terminal test database
```
sqlite3 dealership.db "SELECT * FROM users"
```
## Environment Configuration

## API Usage

## Limitations

## Future work
