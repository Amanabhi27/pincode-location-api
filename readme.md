# 📍 Pincode Location API – FastAPI

## 📌 Project Overview

The Pincode Location API is a REST API developed using Python and FastAPI to retrieve city and state information based on Indian pincodes.

This project is designed for a Direct-to-Consumer (D2C) brand that wants to simplify its customer checkout experience by automatically populating city and state fields when customers enter their pincode.

The API validates pincode inputs, checks the available pincode data, and returns the corresponding location information through structured JSON responses.

It also supports bulk pincode lookup and custom error handling for invalid or unavailable pincodes.

## 🎯 Problem Statement

A D2C brand wants to reduce manual address entry during checkout.

Customers currently need to enter their city and state information manually, which can lead to typing errors and unnecessary friction.

To solve this problem, this project provides a FastAPI-based service that retrieves location information using a customer's pincode.

## 💡 Project Objectives

- Automatically retrieve city and state using a pincode.
- Validate pincode input before processing.
- Retrieve location information from a pincode data source.
- Support individual and bulk pincode lookup.
- Provide structured JSON responses.
- Implement custom exception handling.
- Return meaningful HTTP error responses for invalid or unavailable pincodes.

## 🏗️ Application Architecture

The application follows a request-validation-lookup-response architecture.

1. **Client Application:** A checkout form sends pincode information to the FastAPI server.
2. **FastAPI Server:** Receives and processes incoming API requests.
3. **Pydantic Validation:** Validates incoming request data and pincode formats.
4. **Pincode Database:** Checks whether the requested pincode exists.
5. **Location Response:** Returns the corresponding city and state.
6. **Error Handling:** Returns appropriate error responses when the input is invalid or the pincode is unavailable.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Pydantic | Request validation and response models |
| Uvicorn | Running the FastAPI application |
| JSON | Request and response data format |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Pincode_project/
│
├── main.py
├── data.py
├── models.py
├── exceptions.py
├── requirements.txt
├── .gitignore
└── README.md
```

### File Description

- `main.py` – Contains the FastAPI application and API endpoints.
- `data.py` – Contains the pincode location data.
- `models.py` – Defines Pydantic request and response models.
- `exceptions.py` – Contains custom exception classes and error handling.
- `requirements.txt` – Lists the required Python dependencies.
- `.gitignore` – Specifies files and folders excluded from Git tracking.

## 🔗 API Functionalities

### 1. Retrieve Location by Pincode

Accepts a pincode and retrieves the corresponding city and state information.

### 2. Bulk Pincode Lookup

Allows multiple pincodes to be submitted in a single request.

The bulk lookup functionality processes the requested pincodes and provides information about successful and unsuccessful lookups.

### 3. Input Validation

Validates pincode input using Pydantic field validation and application-level checks.

### 4. Custom Exception Handling

Provides structured error handling for:

- Invalid pincode format.
- Pincode not found in the available data.
- Invalid request data.

## ⚠️ HTTP Error Handling

| HTTP Status | Description |
|---|---|
| 200 | Successful request |
| 404 | Pincode not found |
| 422 | Invalid request or validation error |

## ⚙️ Installation and Execution

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project

```bash
cd Pincode_project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the FastAPI Application

```bash
uvicorn main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## 📖 Interactive API Documentation

FastAPI automatically generates interactive API documentation.

Once the application is running, access:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

These interfaces allow developers to explore and test the available API endpoints.

## 🧠 Key Concepts Implemented

- FastAPI application development.
- POST requests with JSON request bodies.
- Path parameters and request bodies.
- Pydantic field validators.
- Custom exception classes.
- Custom exception handlers.
- HTTP status code handling.
- Individual and bulk pincode lookup.
- Structured JSON responses.

## 🚀 Future Enhancements

- Integrate a centralized pincode database.
- Connect the API with a real-time postal data provider.
- Add automated testing using Pytest.
- Introduce caching for frequently requested pincodes.
- Integrate the API with an e-commerce checkout application.
- Add API authentication and rate limiting.

## 👨‍💻 Author

**Aman Abhishek**

Developed as a practical implementation of Python backend development, REST