# FastAPI Book API

A simple REST API built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy** for managing books. This project was created to practice backend development with CRUD operations, JWT authentication, and REST API design.

## Features

* User registration
* User login with JWT authentication
* Password hashing
* Protected routes
* Book CRUD operations
* Search, filtering, sorting, and pagination
* Request validation with Pydantic
* PostgreSQL database with SQLAlchemy ORM

## Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy 2.0
* Pydantic v2
* JWT
* pwdlib

## Project Structure

```text
.
├── auth.py
├── books.py
├── database.py
├── main.py
├── models.py
├── oauth2.py
├── schemas.py
├── users.py
└── utils.py
```

## Setup

1. Clone the repository.

2. Create a virtual environment.

```bash
python -m venv .venv
```

3. Activate the virtual environment.

4. Install dependencies.

```bash
pip install -r requirements.txt
```

5. Create a `.env` file and configure your database and JWT settings.

6. Run the application.

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Interactive API documentation:

```
http://127.0.0.1:8000/docs
```

## Learning Goals

This project was built to practice:

* FastAPI fundamentals
* SQLAlchemy ORM
* PostgreSQL
* Pydantic validation
* JWT authentication
* REST API development
