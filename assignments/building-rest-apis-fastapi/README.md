# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API for managing a collection of books using FastAPI, Pydantic models, HTTP methods, and status codes.

## 📝 Tasks

### 🛠️ Set Up the API

#### Description
Create a FastAPI application and define the shared data structure for a book.

#### Requirements
Completed program should:

- Install FastAPI and an ASGI server such as Uvicorn
- Create an application in `main.py`
- Define a `Book` model with `id`, `title`, `author`, and `year` fields
- Return a successful health-check response from `GET /health`


### 🛠️ Build the Book Collection Endpoints

#### Description
Implement an in-memory collection of books and endpoints that create, read, update, and delete books.

#### Requirements
Completed program should:

- Store books in a Python list
- Implement `POST /books` to add a book and return HTTP status `201`
- Implement `GET /books` to return all books
- Implement `GET /books/{book_id}` to return one book
- Implement `PUT /books/{book_id}` to replace an existing book
- Implement `DELETE /books/{book_id}` to remove a book
- Return a `404` response when a requested book does not exist


### 🛠️ Add Validation and API Documentation

#### Description
Improve the API with input validation and verify that it is easy to explore and use.

#### Requirements
Completed program should:

- Require non-empty titles and author names
- Require `year` to be a reasonable whole-number year, such as at least `1000`
- Return automatic validation errors for invalid request bodies
- Verify that interactive documentation is available at `/docs`
- Test all endpoints by starting the app with `uvicorn main:app --reload`

