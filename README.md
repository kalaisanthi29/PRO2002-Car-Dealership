# PRO2002 - Project Assignment Car Dealership Backend System
For our assignment we have chosen to build the API-based backend system for the car dealership. 
The systems functionality is listed in section 1 Project Overview, alongside the architectural decisions.

TODO:
1. Fix get all cars to by name -Ole
2. Types for reservation to have four options, change db res status, and add the endpoints for res - Shanti
3. app.py home screen (not front-end) - Both
4. Comments and docstrings - Both
5. Architectural decisions, Environment Configuration and tests - Shanti
6. Add __init__ -Both
7. API Usage -Ole
8. Possibility: start flask app with creating the db if it does not exists and insert some rows to the car table.


## 1 Project Overview/Description
Clearly describe:

#### 1. What system you are building
#### 1. The problem it solves
#### 1. Core domain concepts
#### 1. Target users and roles
#### 1. Scope and limitations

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
Explain clearly how to:

#### 2.1 Install dependencies
#### 2.2 Configure the environment
##### 2.2.1 Firebase set up
1. First go to firebase console and create a new project
2. In firebase go to Product categories-> Security-> Authentication
3. Enable the Firebase Authentication and choose sign-in method Email and password
4. In Project settings under service accounts, generate a private key for the admin SDK. Save the ServiceAccountKey.json in the folder auth.
5. In project settings create a new web app. Create a new file called firebase_config.json and place into the folder auth. Copy the value generated form the new web app into the new file
#### 2.3 Initialize the database
#### 2.4 Run the application locally
#### 2.5 Run tests
#### 2.6 Build and run using Docker

⚠️ These instructions must work exactly as described. During grading, this is the first thing that will be tested.

### Setup and run instructions database (Old)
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
## 3 Environment Configuration

Environment Configuration (TODO)
Explain:

#### 3. Required API keys
#### 3. Database setup
#### 3. Authentication setup
#### 3. Required environment variables
#### 3. Any configuration files
⚠️ Do NOT commit API keys or secrets to the repository. Provide instructions for how others can supply their own credentials.

## 4 API Usage

Provide examples of how to:

#### 4.1 Call key endpoints with example requests
This section provides information on how to call all endpoints in the car dealership system.

##### 4.1.1 Registration API endpoint
1. Prerequisites: The application must be running locally or from the Docker container. You must use Thunder Client extension or the browser. Firebase must be set up with the necessary files and configurations
2. Open Thunder Client in VS Code.
3. In Thunder Client select New Request and choose POST.
4. Enter the URL path provided below.
5. Go to body and select JSON.
6. Enter name, email, and password in the JSON content. Example are provided in below.
7. Click send in Thunder Client.
 
```
URL path for registration:
http://127.0.0.1:5000/registration
```
```
Example registration JSON content:
{
    "name": "YOUR_NAME",
    "email": "YOUR_NAME@email.com",
    "password": "YOUR_PASSWORD"
}
```
##### 4.1.2 Car API endpoints
1. Prerequisites: The application must be running locally or from the Docker container. You must use Thunder Client extension or the browser.
2. In Thunder Client select New Request and choose GET.
3. Paste the URLs provided below in the URL field in Thunder Client and click send.
4. In the browser copy and paste URL paths below and press enter.
5. To view a specific car in the system choose the car by its id.
6. Replace the <id?> in the URL path below with an available id from the car you want to view

```
Link to all cars:
http://127.0.0.1:5000/cars
```
```
Link to a car by its id:
http://127.0.0.1:5000/cars/<id?>
```

##### 4.1.3 Reservation API endpoint
1. Prerequisites: The application must be running locally or from the Docker container. You must use Thunder Client extension or another client extension.
2. To create a new reservation use Thunder Client and make a New Request.
3. Choose POST to create a new reservation.
4. In Thunder Client enter the URL path for Create reservation.
5. Go to body and select JSON.
6. Enter TBD in the JSON content. Example are provided in below.
7. Click send in Thunder Client.

```
Create reservation:
http://127.0.0.1:5000//reservations
```
```
Example create reservation JSON content:
{
    "TBD": ?,
}
```

##### Update a reservation:
1. Prerequisite: Must be logged in as admin. Read section ?
2. To update a reservation use Thunder Client and make a New Request.
3. Choose PATCH to update a reservation.
4. In Thunder Client enter the URL path for Update reservation status.
5. Enter TBD in the JSON content. Example are provided in below.
6. Click send in Thunder Client.

```
Update reservation status (ADMIN ONLY):
http://127.0.0.1:5000//reservations/<id?>
```
```
Example reservation update JSON content:
{
    "TBD": ?,
}
```

#### 4.2 Authenticate requests

#### 4.3 Access protected resources
Prerequisites: The application must be running locally or from the Docker container. You must use Thunder Client extension or the browser. Firebase must be set up with the necessary project settings, files and configurations. Read section ?

##### First step: Get JWT token
1. Open Thunder Client in VS Code.
2. In Thunder Client select New Request and choose POST.
3. Enter the URL path provided below.
4. Go to body and select JSON.
5. Enter email and password in the JSON content. Example are provided below.
6. Click send in Thunder Client.
7. Look for IdToken in the response given by Thunder Client.
8. Copy the id token and go to step two.
```
Firebase login URL path for Thunder client:
https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key=YOUR_API_KEI
```
```
Example login JSON content:
{
    "email": "YOUR_NAME@email.com",
    "password": "YOUR_PASSWORD",
    "returnSecureToken": true
}
```
##### Second step: Access resources
1. Open Thunder Client in VS Code.
2. In Thunder Client make a New Request for the restricted resource.
3. To access the resource go to Auth in Thunder Client.
4. Enter the id token you copied from step one into Bearer.
5. Click send in Thunder Client.

#### 4.4 Use different roles
There are two main role in the car dealership system, which are admin and customer. 

##### How to use the customer role:
The customer role is automatically assigned upon registration and is the default role for in system. The role do not have any custom claims in Firebase authentication. The role can be used for most of the endpoints except giving itself admin role through an endpoint or update an reservation in the system. 

##### How to use the admin role:
The admin role and be used for all endpoints and can be given to a user in the system through a manual script. To get the admin role you have to acquire the User UID from the Firebase console for the user you want to give admin rights. Follow the steps below:<br>

1. Go to https://console.firebase.google.com and select your project.
2. Find authentication and copy the User UID for the user you want to assign admin.
3. Go back to VS Code and run the script `set_system_role.py` found in the auth folder.
4. The script will prompt to enter the User UID from Firebase console.
5. If the User UID exists, both Firebase and the database will update the user to admin.
6. To use the role, read the steps in section: 4.3 Access protected resources.

## 5 Limitations

## 6 Future work
