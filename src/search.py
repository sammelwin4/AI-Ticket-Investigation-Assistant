def find_ticket(ticket_id, tickets):
    """
    Search for a ticket using Ticket ID.
    """

    ticket_id = ticket_id.upper().strip()

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket

    return None