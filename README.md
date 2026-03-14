# FastAPI Todo List Application

This is a simple Todo List application built using FastAPI. It demonstrates how to create a RESTful API for managing todo items with basic CRUD operations. The application is structured following best practices including the use of database models, schemas, and routers to keep the code organized and maintainable.

## Features
- Create, Read, Update, and Delete (CRUD) todos
- SQLite as database
- Data validation using Pydantic schemas
- Organized code structure with routers

## Database Models
The application uses SQLAlchemy to manage the database. The main model is `Todo`, which includes the following fields:
- `id`: Unique identifier for each todo item
- `task`: The task description
- `completed`: Boolean indicating if the task is completed

## Schemas
The schemas define the data formats for requests and responses using Pydantic:
- `TodoBase`: Base schema for todo items
- `TodoCreate`: Schema for creating a new todo item
- `Todo`: Schema for returning a todo item

## Routers
The API is organized using the following routers:
- `todos`: Handles all the todo-related routes, including creation, retrieval, updating, and deletion of todo items.

## Getting Started
1. Clone the repository:
   ```bash
   git clone https://github.com/vishaaljr/todo-list-app-fastapi.git
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   uvicorn app:app --reload
   ```
4. Access the API at `http://localhost:8000/docs` for the interactive documentation.

## License
This project is licensed under the MIT License.