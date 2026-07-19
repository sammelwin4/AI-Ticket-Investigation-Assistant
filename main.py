from src.ticket_loader import load_tickets
from src.search import find_ticket
from src.utils import display_ticket


def main():

    print("=" * 50)
    print("      Ticket Investigation Assistant")
    print("=" * 50)

    tickets = load_tickets()

    ticket_id = input("\nEnter Ticket ID: ")

    ticket = find_ticket(ticket_id, tickets)

    if ticket:
        display_ticket(ticket)
    else:
        print("\nTicket not found.")


if __name__ == "__main__":
    main()