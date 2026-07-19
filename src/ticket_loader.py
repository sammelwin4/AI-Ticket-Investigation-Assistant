import json
import os


def load_tickets():
    """
    Load support tickets from the JSON file.

    Returns:
        list: List of ticket dictionaries.
    """

    file_path = os.path.join("data", "tickets.json")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            tickets = json.load(file)

        print(f"✅ Successfully loaded {len(tickets)} tickets.")
        return tickets

    except FileNotFoundError:
        print("❌ Error: tickets.json file not found.")
        return []

    except json.JSONDecodeError:
        print("❌ Error: Invalid JSON format.")
        return []

    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        return []