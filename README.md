# Student Management System API

## Project Overview

This is a Student Management System REST API developed using **Python, FastAPI, and Pydantic**.

This API allows users to manage student records. Users can create, read, update, delete, filter, sort, and paginate student data.

Student information is stored in a JSON file (`student.json`).

## Technologies Used

- Python
- FastAPI
- Pydantic
- JSON
- Uvicorn

## Features

1. **Get All Students** – Retrieve all student records.
2. **Get Student By ID** – Retrieve a specific student using their ID.
3. **Filter Students** – Filter students based on their course.
4. **Sort Students** – Sort students by marks, age, or ID.
5. **Pagination** – Display student records page by page.
6. **Create Student** – Add a new student.
7. **Update Student** – Update existing student information.
8. **Delete Student** – Delete a student using their ID.

## Project Structure

```text
Student-Management-System/
│
├── main.py
├── student.json
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to Project Folder

```bash
cd Student-Management-System
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn pydantic email-validator
```

### 4. Run the Project

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/student` | Get all students |
| GET | `/stud/{student_id}` | Get student by ID |
| GET | `/filter?course=MCA` | Filter students by course |
| GET | `/sort?sort_by=marks&order=desc` | Sort students |
| GET | `/paginate?page=1&limit=2` | Paginate students |
| POST | `/create` | Create a new student |
| PUT | `/updata/{student_id}` | Update student |
| DELETE | `/delete/{student_id}` | Delete student |

## Student JSON Format

Example student data:

```json
{
    "1": {
        "name": "Rahul",
        "age": 22,
        "email": "rahul@gmail.com",
        "course": "MCA",
        "semester": 2,
        "marks": 85,
        "city": "Prayagraj"
    }
}
```

## API Documentation

After running the server, open the following URL in your browser:

**Swagger UI:**

http://127.0.0.1:8000/docs

**ReDoc:**

http://127.0.0.1:8000/redoc

## Learning Objectives

Through this project, I learned:

- Creating REST APIs using FastAPI.
- Data validation using Pydantic models.
- Handling HTTP exceptions.
- Performing CRUD operations.
- Reading and writing JSON files.
- Implementing filtering and sorting.
- Implementing pagination.
- Working with HTTP methods (GET, POST, PUT, DELETE).

## Author

Developed as a Python Backend Development Practice Project.