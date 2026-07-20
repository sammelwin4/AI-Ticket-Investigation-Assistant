def classify_ticket(ticket):
    """
    Classify the ticket based on keywords in title and description.
    """

    text = (ticket["title"] + " " + ticket["description"]).lower()

    if any(word in text for word in ["login", "authentication", "401", "unauthorized"]):
        return "Authentication"

    elif any(word in text for word in ["payment", "billing", "transaction"]):
        return "Payment"

    elif any(word in text for word in ["database", "sql", "timeout"]):
        return "Database"

    elif any(word in text for word in ["network", "latency", "dns"]):
        return "Network"

    elif any(word in text for word in ["api", "503", "500"]):
        return "API"

    return "General"