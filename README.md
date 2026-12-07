# PRO2002 - Project Assignment Car Dealership Backend System

For our assignment, we have chosen to build an API-based backend system for a car dealership. The system's functionality and architectural decisions are described in the project overview.

TODO:
1. Fix get all cars to by name - Ole
2. Confirm reservation status options - Both
3. app.py home screen (not front-end) - Both
4. Review comments and docstrings - Both
5. Review project file structure - Both
6. Complete API Usage - Ole
7. Complete Docker instructions - Both

1. app.py home screen (not front-end) - Both
2. Comments and docstrings - Both
3. Possibility: start flask app with creating the db if it does not exists and insert some rows to the car table.


## 1 Project Overview/Description

#### 1. What system we are building

We are building an API-based backend system for a car dealership using Python, Flask, SQLite and Firebase.

#### 2. The problem it solves

The system helps car dealerships manage their cars, users and reservations. It also prevents multiple users from having active reservations for the same car.

#### 3. Core domain concepts

The main domain concepts are cars, users, reservations, user roles and car availability.

#### 4. Target users and roles

The system has two user roles: customers and administrators. Customers can view cars and create reservations, while administrators can also update reservation statuses.

#### 5. Scope and limitations

The project focuses on backend functionality, authentication, database operations and reservation management. A graphical user interface is outside the scope of this project.

#### 1.1 System functionality

The system provides the following functionality:

- User registration and login through Firebase.
- Authentication and role-based access control.
- Viewing cars and individual car details.
- Creating car reservations.
- Updating reservation statuses as an administrator.
- Automatically updating car availability when a reservation is created or its status changes.
- Preventing conflicting reservations for the same car.

#### 1.2 Architectural decisions

##### Layered architecture

We chose a layered architecture to separate the different responsibilities within the application.

- Routes handle HTTP requests, input validation and responses.
- Services handle the business logic.
- Data access handles communication with the SQLite database.
- Models represent the main objects in the system.

This makes the code easier to maintain, test and modify without affecting other parts of the application.

##### Factory pattern

The RegistrationFactory handles validation of registration details and the creation of User objects. It checks the required fields and email format. New users are assigned the customer role by default.

This keeps the registration logic in one place and ensures that user objects are created consistently.

##### Observer pattern

We use the Observer pattern to manage car availability when a reservation is created or its status changes.

The ReservationService acts as the subject, while the CarAvailabilityObserver acts as the observer. When a reservation is created, confirmed or cancelled, the service notifies the observer, which updates car availability accordingly.

This separates reservation logic from car availability logic.

##### Database transactions

Reservation changes and car availability updates are handled within the same database transaction. If an operation fails, the changes are rolled back. This helps prevent inconsistent data and conflicting reservations.

##### Authentication and authorisation

Firebase is used for authentication. Protected endpoints require a valid bearer token. The authentication decorator checks the token and the required user role.

Both customers and administrators can create reservations, but only administrators can update reservation statuses.

#### 1.3 Project file structure

#### 1.3 Project file structure

* = Local configuration and database files not included in Git.

The project file structure is additional information to display where to put the files that is not included in the project delivery. 
```
PRO2002-Car-Dealership/
├── .gitignore
├── Dockerfile
├── README.md
├── app.py
├── pytest.ini
├── requirements.txt
├── car_dealership_api/
│   ├── __init__.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── firebase_config.json*
│   │   ├── firebase_data_access.py
│   │   ├── firebase_token_auth.py
│   │   ├── serviceAccountKey.json*
│   │   └── set_system_role.py
│   ├── data/
│   │   ├── __init__.py
│   │   ├── car_data_access.py
│   │   ├── db.py
│   │   ├── dealership.db*
│   │   ├── reservation_data_access.py
│   │   ├── schema.sql
│   │   └── user_data_access.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── car.py
│   │   ├── registrationFactory.py
│   │   ├── reservation.py
│   │   └── users.py
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── authentication_decorator.py
│   │   ├── car_routes.py
│   │   ├── reservation_routes.py
│   │   └── user_routs.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── car_availability_observer.py
│   │   ├── car_service.py
│   │   ├── reservation_service.py
│   │   └── user_registration_service.py
│   └── types/
│       ├── __init__.py
│       └── roles.py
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
    ├── routes/
    ├── services/
    ├── types/
    └── __init__.py
└── testing/
    ├── __init__.py
    ├── integration/
    │   ├── __init__.py
    │   ├── db_test_helper.py
    │   ├── auth/
    │   │   ├── __init__.py
    │   │   └── test_set_role_in_firebae_and_db.py
    │   ├── data/
    │   │   ├── __init__.py
    │   │   ├── test_car_data_access.py
    │   │   └── test_user_data_access.py
    │   ├── routes/
    │   │   ├── __init__.py
    │   │   ├── test_authentication_decorator.py
    │   │   ├── test_registration_endpoint.py
    │   │   └── test_reservation_endpoint.py
    │   └── services/
    │       ├── __init__.py
    │       └── test_reservation_service.py
    └── unit/
        ├── __init__.py
        ├── models/
        │   ├── __init__.py
        │   ├── test_reservation.py
        │   └── test_users_model.py
        └── services/
            ├── test_car_availability_observer.py
            ├── test_car_service.py
            └── test_reservation_service.py
    │   ├── data/
    │   ├── routes/
    │   └── db_test_helper.py
    ├── unit/
    │   ├── __init__.py
    │   ├── models/
    │   └─ services/
    └────────────────────────    
```


## 2 Setup and run instructions

#### 2.1 Install dependencies

Open the terminal in the project root and install the required dependencies by running:

```cmd
python -m pip install -r requirements.txt
```
pip install -r requirements.txt
```

#### 2.2 Configure the environment

Before running the application, Firebase must be configured for authentication. Follow the steps below to set up Firebase and add the required configuration files to the project.

##### 2.2.1 Firebase setup

1. Go to the Firebase Console and create a new project.
2. In Firebase, go to Product categories, Security and Authentication.
3. Enable Firebase Authentication and choose Email and password as the sign-in method.
4. In Project settings, under Service accounts, generate a private key for the Admin SDK. Save the file as `serviceAccountKey.json` in the `car_dealership_api/auth/` folder.
5. In Project settings, create a new web app. Create a file called `firebase_config.json` in the `car_dealership_api/auth/` folder and add the configuration values generated for the web app in JSON format.

##### 2.2.1 Firebase set up
1. Visit https://firebase.google.com/
2. Make an account or sign in with an existing account. 
3. Visit https://console.firebase.google.com/ or go to Firebase console and create a new Firebase project. For example: car-dealership-api
4. In firebase go to Product categories-> Security-> Authentication
5. Enable the Firebase Authentication and choose sign-in method Email and password
6. In Project settings under service accounts, generate a private key for the admin SDK. Save the ServiceAccountKey.json in the folder auth.
7. In project settings create a new web app. Create a new file called firebase_config.json and place into the folder auth. Copy the value generated form the new web app into the new file

#### 2.3 Initialize the database

Make sure SQLite is installed before running the following commands.

Open CMD in the project root and navigate to the data folder:

```cmd
cd car_dealership_api\data\
```

Create the database using the schema file:

```cmd
sqlite3 dealership.db < schema.sql
```

This creates the SQLite database with the required tables and example cars.

Return to the project root:

```cmd
cd ..\..
```

#### 2.4 Run the application locally

Make sure the dependencies are installed, Firebase is configured and the database is initialized.

From the project root, run:

```cmd
python app.py
```

The application will be available at:

http://localhost:5000

The API endpoints can be tested using an API client such as Thunder Client or Postman.

#### 2.5 Run tests

We use pytest for unit and integration testing.

Unit tests check individual models, services and observer behaviour. Integration tests check how different parts of the application work together, including database operations, authentication and API endpoints.

Temporary SQLite databases are used for database integration tests to avoid changing the main database.

To run the tests, open the terminal in the project root and run:

```bash
python -m pytest --ignore=testing/integration/auth/test_set_role_in_firebae_and_db.py
```

The Firebase role integration test is currently excluded because it is intended to use the production database and Firebase and has not been fully implemented.

The remaining 48 tests passed successfully.

#### 2.6 Build and run using Docker

TODO: Add the tested Docker build and run commands.
1. Prerequisites: You must have Docker desktop installed and running.
2. Open the terminal (CMD) and make sure you are in the root folder of the project.
3. In the terminal, copy and paste the command below in the terminal to build the docker image.
```
docker build -t car-dealership-api .
```
4. To run the docker image enter the command below:
```
docker run --rm -p 5000:5000 -v "%cd%/car_dealership_api/auth/serviceAccountKey.json:/car_dealership_api/auth/serviceAccountKey.json:ro" -v "%cd%/car_dealership_api/auth/firebase_config.json:/car_dealership_api/auth/firebase_config.json:ro" -v "%cd%/car_dealership_api/data/dealership.db:/car_dealership_api/data/dealership.db" car-dealership-api
```

5. If a running instance of a Docker image is run successfully, the application will be available to visit with the link below or used in Thunder client. 
```
Example:
http://localhost:5000/
```

## 3 Environment Configuration

The application uses SQLite for data storage and Firebase for authentication.

#### Firebase configuration

The following configuration files are stored locally in `car_dealership_api/auth/`:

- `serviceAccountKey.json`
- `firebase_config.json`

The service account key is used to initialise the Firebase Admin SDK. Developers must provide their own Firebase configuration files.

#### Database configuration

The SQLite database is located at `car_dealership_api/data/dealership.db`. The database structure is defined in `schema.sql`.

#### Environment variables

The current implementation uses local configuration files for Firebase authentication rather than environment variables.

#### Security

Firebase credentials and the local SQLite database are excluded from Git through `.gitignore` and from Docker builds through `.dockerignore`.

Private credentials must not be committed to the repository or included in Docker images.

## 4 API Usage

#### 4.1 Call key endpoints

#### 4.2 Authenticate requests and access protected resources

#### 4.3 Example requests and JSON payloads

#### 4.4 Use different roles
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
    "name": "customer",
    "email": "customer@email.com",
    "password": "12345678"
}
```
```
Example registration JSON content:
{
    "name": "admin",
    "email": "admin@email.com",
    "password": "12345678"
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
    "car_id": 1,
    "reservation_date": "2026-12-07"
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
    "reservation_status": "Confirmed"
}
``` 

#### 4.2 Access protected resources and authenticate requests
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

#### 4.3 Use different roles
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

- The system does not include a graphical user interface.
- Firebase requires an internet connection for authentication.
- SQLite is suitable for the current project but may not be ideal for a larger system with many simultaneous users.
- Cars are added directly to the database rather than through an API endpoint.
- The Firebase role integration test has not been fully implemented.

## 6 Future work

The system could be further developed by:

- Adding a frontend for customers and administrators.
- Adding endpoints for administrators to add, update and remove cars.
- Allowing customers to view and manage their own reservations.
- Using PostgreSQL if the system needs to support more users.
- Expanding the integration tests for Firebase authentication.
