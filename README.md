# High-Volume Real Estate Search API

A scalable Real Estate Search API built using **Python FastAPI** and **MySQL**.

## Features

- JWT-based user authentication
- Property search and filtering
- City, price and bedroom filters
- Sorting and cursor-based pagination
- MySQL database integration
- Indexed database queries
- 100,000+ generated property records
- API documentation using Swagger UI

## Technology Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy
- PyJWT
- Pydantic

## Installation

1. Clone the repository:

```bash
git clone https://github.com/rabaribhavin5089-commits/real-estate-search-api.git
```

2. Open the project folder:

```bash
cd real-estate-search-api
```

3. Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv passlib python-jose email-validator
```

4. Create a `.env` file using the environment variables described in your project setup.

5. Start the server:

```bash
python -m uvicorn app.main:app --reload
```

## API Documentation

After starting the server, open:

http://127.0.0.1:8000/docs

## Performance

- Dataset: 100,000+ property records
- Composite database indexes
- Cursor-based pagination
- Measured indexed query execution: approximately 47 ms

See `CAPACITY_ESTIMATE.md` for capacity planning details.

## Project Status

Core API implementation completed. Further load testing is required to validate 10× capacity.

## Author

Bhavin