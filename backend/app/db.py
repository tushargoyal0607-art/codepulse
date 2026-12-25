from pymongo import ASCENDING, MongoClient
from app.config import DB_NAME, MONGO_URI

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

users = db["users"]
submissions = db["submissions"]
problems = db["problems"]


def ensure_indexes() -> None:
    users.create_index([("platform", ASCENDING), ("handle", ASCENDING)], unique=True)
    submissions.create_index([("platform", ASCENDING), ("id", ASCENDING)], unique=True)
    problems.create_index(
        [("platform", ASCENDING), ("contestId", ASCENDING), ("index", ASCENDING)],
        unique=True,
    )


ensure_indexes()
