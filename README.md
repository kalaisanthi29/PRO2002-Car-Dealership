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
```


## 2 Setup and run instructions

#### 2.1 Install dependencies

Open the terminal in the project root and install the required dependencies by running:

```cmd
python -m pip install -r requirements.txt
```

#### 2.2 Configure the environment

Before running the application, Firebase must be configured for authentication. Follow the steps below to set up Firebase and add the required configuration files to the project.

##### 2.2.1 Firebase setup

1. Go to the Firebase Console and create a new project.
2. In Firebase, go to Product categories, Security and Authentication.
3. Enable Firebase Authentication and choose Email and password as the sign-in method.
4. In Project settings, under Service accounts, generate a private key for the Admin SDK. Save the file as `serviceAccountKey.json` in the `car_dealership_api/auth/` folder.
5. In Project settings, create a new web app. Create a file called `firebase_config.json` in the `car_dealership_api/auth/` folder and add the configuration values generated for the web app in JSON format.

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
