def display_ticket(ticket):
    """
    Display ticket information in a readable format.
    """

    print("\n" + "=" * 50)
    print("           Ticket Details")
    print("=" * 50)

    print(f"Ticket ID      : {ticket['ticket_id']}")
    print(f"Title          : {ticket['title']}")
    print(f"Description    : {ticket['description']}")
    print(f"Severity       : {ticket['severity']}")
    print(f"Status         : {ticket['status']}")
    print(f"Assigned Group : {ticket['assigned_group']}")
    print(f"Labels         : {', '.join(ticket['labels'])}")

    print("=" * 50)