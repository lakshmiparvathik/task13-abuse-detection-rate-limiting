# Task 13 - Abuse Detection & Rate Limiting

## Objective

Implement and test an Abuse Detection and Rate Limiting system using FastAPI to prevent excessive requests and abusive API usage.

## Technologies Used

* Python 3.11
* FastAPI
* Uvicorn
* Swagger UI

## Features

* Interview Session Start API
* Abuse Detection
* Rate Limiting
* Request Monitoring
* Request Blocking
* Abuse Score Calculation

## API Endpoints

* GET /
* GET /interview/start
* GET /interview/question
* GET /abuse-status

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run the Project

```bash
python -m uvicorn main:app --reload
```

Open:
http://127.0.0.1:8000

Swagger Documentation:
http://127.0.0.1:8000/docs

## Testing Results

* Server started successfully.
* API documentation accessible through Swagger UI.
* Normal requests returned HTTP 200.
* Excessive requests returned HTTP 429 (Too Many Requests).
* Abuse score increased for repeated requests.
* Request blocking worked successfully.

## Conclusion

The system successfully detects abusive request patterns and blocks excessive requests using rate limiting.

## Author

Kurasala Sri Naga Lakshmi Parvathi
