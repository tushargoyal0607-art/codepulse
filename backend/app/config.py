import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", os.getenv("MONGODB_URI", "mongodb://127.0.0.1:27017"))
DB_NAME = os.getenv("DB_NAME", "codepulse")
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173,http://localhost:3000,http://127.0.0.1:3000",
    ).split(",")
    if origin.strip()
]
CODEFORCES_API_URL = os.getenv("CODEFORCES_API_URL", "https://codeforces.com/api")
