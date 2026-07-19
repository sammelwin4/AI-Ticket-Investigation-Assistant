from src.ticket_loader import load_tickets


def main():
    print("=" * 50)
    print("     Ticket Investigation Assistant")
    print("=" * 50)

    tickets = load_tickets()

    print("\nAvailable Tickets\n")

    for ticket in tickets:
        print(f"{ticket['ticket_id']} - {ticket['title']}")


if __name__ == "__main__":
    main()