from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from collections import defaultdict
import time

app = FastAPI(title="Task 13 - Abuse Detection and Rate Limiting")

RATE_LIMIT = 5
TIME_WINDOW = 60
BLOCK_THRESHOLD = 10

request_logs = defaultdict(list)
abuse_scores = defaultdict(int)


def get_client_ip(request: Request):
    return request.client.host


@app.middleware("http")
async def abuse_detection_middleware(request: Request, call_next):
    client_ip = get_client_ip(request)
    current_time = time.time()

    request_logs[client_ip] = [
        req_time for req_time in request_logs[client_ip]
        if current_time - req_time < TIME_WINDOW
    ]

    request_logs[client_ip].append(current_time)

    if len(request_logs[client_ip]) > RATE_LIMIT:
        abuse_scores[client_ip] += 2

        if abuse_scores[client_ip] >= BLOCK_THRESHOLD:
            return JSONResponse(
                status_code=429,
                content={
                    "message": "Request blocked due to abusive activity",
                    "client_ip": client_ip,
                    "abuse_score": abuse_scores[client_ip]
                }
            )

        return JSONResponse(
            status_code=429,
            content={
                "message": "Too many requests. Please try again later.",
                "client_ip": client_ip,
                "abuse_score": abuse_scores[client_ip]
            }
        )

    response = await call_next(request)
    return response


@app.get("/")
def home():
    return {"message": "Abuse Detection and Rate Limiting API is running"}


@app.get("/interview/start")
def start_interview():
    return {"message": "Interview session started successfully"}


@app.get("/interview/question")
def get_question():
    return {"question": "Tell me about yourself."}


@app.get("/abuse-status")
def abuse_status(request: Request):
    client_ip = get_client_ip(request)
    return {
        "client_ip": client_ip,
        "request_count": len(request_logs[client_ip]),
        "abuse_score": abuse_scores[client_ip],
        "status": "Blocked" if abuse_scores[client_ip] >= BLOCK_THRESHOLD else "Active"
    }