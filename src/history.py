import json
import os
from datetime import datetime

HISTORY_FILE = "data/history.json"


def save_history(ticket, category, severity, team):
    """
    Save the completed investigation to history.json
    """

    os.makedirs("data", exist_ok=True)

    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        history = []

    history.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "ticket_id": ticket.get("ticket_id", "N/A"),
        "title": ticket.get("title", "N/A"),
        "category": category,
        "severity": severity,
        "team": team,
        "status": "Completed"
    })

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def view_history():
    """
    Display investigation history with filtering options.
    """

    if not os.path.exists(HISTORY_FILE):
        print("\nNo investigation history found.")
        return

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        print("\nUnable to read investigation history.")
        return

    if not history:
        print("\nNo investigations yet.")
        return

    print("\n")
    print("=" * 70)
    print("              INVESTIGATION HISTORY")
    print("=" * 70)

    print("\n1. Show All")
    print("2. Search by Ticket ID")
    print("3. Filter by Category")
    print("4. Filter by Severity")
    print("5. Filter by Team")

    choice = input("\nChoose an option: ").strip()

    filtered = history

    if choice == "2":
        ticket_id = input("Ticket ID: ").strip().upper()
        filtered = [
            h for h in history
            if h.get("ticket_id", "").upper() == ticket_id
        ]

    elif choice == "3":
        category = input("Category: ").strip().lower()
        filtered = [
            h for h in history
            if h.get("category", "").lower() == category
        ]

    elif choice == "4":
        severity = input("Severity (SEV-1/SEV-2/SEV-3): ").strip().upper()
        filtered = [
            h for h in history
            if h.get("severity", "").upper() == severity
        ]

    elif choice == "5":
        team = input("Team: ").strip().lower()
        filtered = [
            h for h in history
            if h.get("team", "").lower() == team
        ]

    if not filtered:
        print("\nNo matching investigations found.")
        return

    print("\n")
    print("=" * 70)
    print("INVESTIGATION HISTORY")
    print("=" * 70)

    for item in filtered:
        print(f"\nTime       : {item.get('timestamp', 'N/A')}")
        print(f"Ticket ID  : {item.get('ticket_id', 'N/A')}")
        print(f"Title      : {item.get('title', 'N/A')}")
        print(f"Category   : {item.get('category', 'N/A')}")
        print(f"Severity   : {item.get('severity', 'N/A')}")
        print(f"Team       : {item.get('team', 'N/A')}")
        print(f"Status     : {item.get('status', 'N/A')}")
        print("-" * 70)