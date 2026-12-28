import argparse
import json
import sys


def summarize(path):
    with open(path, encoding="utf-8") as file:
        activities = json.load(file)

    if not isinstance(activities, list):
        raise ValueError("the JSON root must be an array")

    counts = {"planned": 0, "done": 0}
    for index, activity in enumerate(activities, 1):
        if not isinstance(activity, dict):
            raise ValueError(f"entry {index} must be an object")
        title = activity.get("title")
        status = activity.get("status")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"entry {index} must have a non-empty string title")
        if not isinstance(status, str) or status not in counts:
            raise ValueError(f"entry {index} status must be 'planned' or 'done'")
        counts[status] += 1

    return len(activities), counts


def main():
    parser = argparse.ArgumentParser(description="Summarize learning activities.")
    parser.add_argument("path", help="path to a JSON array of learning activities")
    args = parser.parse_args()

    try:
        total, counts = summarize(args.path)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Total: {total}")
    print(f"Planned: {counts['planned']}")
    print(f"Done: {counts['done']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
