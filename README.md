# PRO2002 - Project Assignment Car Dealership Backend System
For our assignment we have chosen to build the API-based backend system for the car dealership. 
The systems functionality is listed in section 1 Project Overview, alongside the architectural decisions.

TODO:

1. app.py home screen (not front-end) - Both
2. Comments and docstrings - Both
3. Possibility: start flask app with creating the db if it does not exists and insert some rows to the car table.


## 1 Project Overview/Description
Clearly describe:

#### 1. What system you are building
#### 1. The problem it solves
#### 1. Core domain concepts
#### 1. Target users and roles
#### 1. Scope and limitations

#### 1.1 The systems functionalists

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
The project file structure is additional information to display where to put the files that is not included in the project delivery. 
```
* = Not included in commits or on github.
PRO2002-Car-Dealership/
├── .dockerignore
├── .gitignore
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
    ├── routes/
    ├── services/
    ├── types/
    └── __init__.py
└── testing/
    ├── integration/
    │   ├── __init__.py
    │   ├── auth/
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
Explain clearly how to:

#### 2.1 Install dependencies
```
pip install -r requirements.txt
```

#### 2.2 Configure the environment


##### 2.2.1 Firebase set up
1. Visit https://firebase.google.com/
2. Make an account or sign in with an existing account. 
3. Visit https://console.firebase.google.com/ or go to Firebase console and create a new Firebase project. For example: car-dealership-api
4. In firebase go to Product categories-> Security-> Authentication
5. Enable the Firebase Authentication and choose sign-in method Email and password
6. in Firebase console -> Authentication, go to settings -> Password policy and set Password length requirements to 8.
7. In Project settings under service accounts, generate a private key for the admin SDK. Save the ServiceAccountKey.json in the folder auth.
8. In project settings create a new web app. Create a new file called firebase_config.json and place into the folder auth. Copy the value generated form the new web app into the new file.

#### 2.3 Initialize the database
#### 2.4 Run the application locally
#### 2.5 Run tests
We use pytest for unit and integration testing.

Unit tests check individual models, services and observer behaviour. Integration tests check how different parts of the application work together, including database operations, authentication and API endpoints.

Temporary SQLite databases are used for database integration tests to avoid changing the main database.

To run the tests, open the terminal in the project root and run:

```bash
python -m pytest --ignore=testing/integration/auth/test_set_role_in_firebae_and_db.py
```

The Firebase role integration test is currently excluded because it is intended to use the production database and Firebase.

The remaining 48 tests passed successfully.

#### 2.6 Build and run using Docker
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

5. If a running instance of a Docker image has started successfully, the application will be available to visit with the link below or used in Thunder client. 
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

Firebase credentials and the local SQLite database are excluded from Git through `.gitignore`. Private credentials must not be committed to the repository or included in Docker images.


## 4 API Usage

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
3. Paste the URLs provided below in the URL field in Thunder Client.
4. In Thunder Client -> Auth -> Bearer, insert the id token provided at login. 
5. Click send in Thunder Client.
6. In the browser copy and paste URL paths below and press enter.
7. To view a specific car in the system choose the car by its id.
8. Replace the <id?> in the URL path below with an available id from the car you want to view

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
6. Enter example content in the JSON content. Example are provided below.
7. In Thunder Client -> Auth -> Bearer, insert the id token provided at login
8. Click send in Thunder Client.

```
Create reservation:
http://127.0.0.1:5000//reservations
```
```
Example create reservation JSON content:
{
    "car_id": 1,
    "reservation_date": "YYYY-MM-DD"
}
```

##### Update a reservation:
1. Prerequisite: Must be logged in as admin. Read section 4.2.
2. To update a reservation use Thunder Client and make a New Request.
3. Choose PATCH to update a reservation.
4. In Thunder Client enter the URL path for Update reservation status.
5. Enter the example in the JSON content. Example are provided below.
6. In Auth -> Bearer, insert the id token provided at login (Admin only).
7. Click send in Thunder Client.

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
    "email": "customer@email.com",
    "password": "12345678",
    "returnSecureToken": true
}
```
##### Second step: Access resources
1. Open Thunder Client in VS Code.
2. In Thunder Client make a New Request for the restricted resource.
3. To access the resource go to Auth in Thunder Client.
4. Enter the id token you copied from step one into Auth -> Bearer.
5. Click send in Thunder Client.

#### 4.3 Use different roles
There are two main role in the car dealership system, those are admin and customer. 

##### How to use the customer role:
The customer role is automatically assigned upon registration and is the default role for in system. The role do not have any custom claims in Firebase authentication. The role can be used for most of the endpoints except giving itself admin role through an endpoint or update an reservation in the system. 

##### How to use the admin role:
The admin role and be used for all endpoints and can be given to a user in the system through a manual script. To get the admin role you have to acquire the User UID from the Firebase console for the user you want to give admin rights. Follow the steps below:<br>

1. Go to https://console.firebase.google.com and select your project.
2. Find authentication and copy the User UID for the user you want to assign admin.
3. Go back to VS Code and run the script `set_system_role.py` found in the auth folder.
4. The script will prompt to enter the User UID from Firebase console.
5. If the User UID exists, both Firebase and the database will update the user to admin.
6. To use the role, read the steps in section: 4.2 Access protected resources and authenticate requests.

## 5 Limitations

## 6 Future work
