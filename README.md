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

Provide examples of how to:

#### 4. Call key endpoints
#### 4. Authenticate requests
#### 4. Access protected resources
#### 4. Include example requests and example JSON payloads where relevant.
#### 4. Use different roles

## 5 Limitations

## 6 Future work
