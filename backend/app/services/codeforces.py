import requests
from app.config import CODEFORCES_API_URL


def fetch_user_status(handle: str, start_from: int = 1, count: int = 10) -> list[dict]:
    url = f"{CODEFORCES_API_URL.rstrip('/')}/user.status"
    response = requests.get(
        url,
        params={
            "handle": handle,
            "from": start_from,
            "count": count,
        },
        timeout=15,
    )
    response.raise_for_status()
    payload = response.json()
    if payload.get("status") != "OK":
        raise RuntimeError(payload.get("comment", "Codeforces API error"))
    return payload.get("result", [])
