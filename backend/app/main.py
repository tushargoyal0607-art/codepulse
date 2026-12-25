import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.config import CORS_ORIGINS
from app.services.sync import sync_user_submissions

app = FastAPI(title="CodePulse API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/sync/{handle}")
def sync_handle(handle: str):
    try:
        count = sync_user_submissions(handle)
    except requests.HTTPError as exc:
        status = 400 if exc.response is not None and exc.response.status_code == 400 else 502
        raise HTTPException(status_code=status, detail=str(exc)) from exc
    except (requests.RequestException, RuntimeError) as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return {"handle": handle, "new_submissions": count}
