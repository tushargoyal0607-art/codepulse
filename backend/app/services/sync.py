import time
from datetime import datetime, timezone
from app.db import problems, submissions, users
from app.services.codeforces import fetch_user_status

DEFAULT_PLATFORM = "codeforces"


def _upsert_problem(platform: str, sub_doc: dict) -> None:
    contest_id = sub_doc["contestId"]
    index = sub_doc["index"]
    verdict = sub_doc["verdict"]
    is_contest = sub_doc["participantType"] == "CONTESTANT"

    set_fields = {
        "name": sub_doc["name"],
        "rating": sub_doc["rating"],
        "tags": sub_doc["tags"],
        "last_verdict": verdict,
    }
    set_on_insert_fields = {}

    if verdict == "OK":
        set_fields["solved"] = True
    else:
        set_on_insert_fields["solved"] = False

    if is_contest:
        set_fields["is_contest_attempt"] = True
    else:
        set_on_insert_fields["is_contest_attempt"] = False

    update_doc = {
        "$inc": {"attempts": 1},
        "$set": set_fields,
    }
    if set_on_insert_fields:
        update_doc["$setOnInsert"] = set_on_insert_fields

    problems.update_one(
        {"platform": platform, "contestId": contest_id, "index": index},
        update_doc,
        upsert=True,
    )


def sync_user_submissions(handle: str, platform: str = DEFAULT_PLATFORM) -> int:
    user_doc = users.find_one({"platform": platform, "handle": handle})
    last_submission_id = user_doc.get("last_submission_id", 0) if user_doc else 0

    new_subs = []
    start_from = 1
    page_size = 100

    while True:
        if start_from > 1:
            time.sleep(2)

        batch = fetch_user_status(handle, start_from=start_from, count=page_size)
        if not batch:
            break

        reached_old = False
        for sub in batch:
            if sub["id"] <= last_submission_id:
                reached_old = True
                break
            new_subs.append(sub)

        if reached_old or len(batch) < page_size:
            break

        start_from += page_size

    inserted_count = 0
    max_id = last_submission_id

    for sub in reversed(new_subs):
        problem = sub.get("problem", {})
        author = sub.get("author", {})
        sub_id = sub["id"]
        if sub_id > max_id:
            max_id = sub_id

        sub_doc = {
            "platform": platform,
            "id": sub_id,
            "contestId": sub.get("contestId", problem.get("contestId")),
            "index": problem.get("index"),
            "name": problem.get("name"),
            "rating": problem.get("rating"),
            "tags": problem.get("tags", []),
            "verdict": sub.get("verdict"),
            "participantType": author.get("participantType"),
            "creationTimeSeconds": sub.get("creationTimeSeconds"),
        }

        result = submissions.update_one(
            {"platform": platform, "id": sub_id},
            {"$setOnInsert": sub_doc},
            upsert=True,
        )

        if result.upserted_id is not None:
            inserted_count += 1
            _upsert_problem(platform, sub_doc)

    users.update_one(
        {"platform": platform, "handle": handle},
        {
            "$set": {
                "last_submission_id": max_id,
                "last_synced_at": datetime.now(timezone.utc),
            }
        },
        upsert=True,
    )

    return inserted_count
