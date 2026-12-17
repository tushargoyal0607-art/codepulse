import sys
from app.services.codeforces import fetch_user_status


def main() -> None:
    handle = sys.argv[1] if len(sys.argv) > 1 else "tourist"
    submissions = fetch_user_status(handle, 1, 10)
    for sub in submissions:
        problem = sub.get("problem", {})
        print(
            {
                "id": sub.get("id"),
                "contestId": sub.get("contestId", problem.get("contestId")),
                "index": problem.get("index"),
                "name": problem.get("name"),
                "verdict": sub.get("verdict"),
                "tags": problem.get("tags", []),
            }
        )


if __name__ == "__main__":
    main()
