import json
import os
from collections import Counter

HISTORY_FILE = "data/history.json"


def show_dashboard():

    if not os.path.exists(HISTORY_FILE):
        print("\nNo investigation history found.")
        return

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        history = json.load(file)

    if len(history) == 0:
        print("\nNo investigations available.")
        return

    total = len(history)

    categories = Counter(item["category"] for item in history)
    severities = Counter(item["severity"] for item in history)
    teams = Counter(item["team"] for item in history)

    print("\n")
    print("=" * 65)
    print("              SUPPORT OPERATIONS DASHBOARD")
    print("=" * 65)

    print(f"\nTotal Investigations : {total}")

    print("\nTicket Categories")
    print("-" * 65)

    for category, count in categories.items():
        print(f"{category:<25} {count}")

    print("\nSeverity Distribution")
    print("-" * 65)

    for severity, count in severities.items():
        print(f"{severity:<25} {count}")

    print("\nAssigned Teams")
    print("-" * 65)

    for team, count in teams.items():
        print(f"{team:<25} {count}")

    print("\nMost Common Category")

    top_category = categories.most_common(1)[0]

    print(f"{top_category[0]} ({top_category[1]} tickets)")

    print("\nMost Active Team")

    top_team = teams.most_common(1)[0]

    print(f"{top_team[0]} ({top_team[1]} tickets)")

    print("\nRecent Investigations")
    print("-" * 65)

    recent = history[-5:]

    for item in reversed(recent):

        print(
            f"{item['timestamp']} | "
            f"{item['ticket_id']} | "
            f"{item['category']} | "
            f"{item['severity']}"
        )

    print("=" * 65)
    