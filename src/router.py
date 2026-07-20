def route_ticket(category):
    """
    Route ticket to the appropriate support team.
    """

    routes = {
        "Authentication": "Identity Support",
        "Payment": "Payments Team",
        "Database": "Database Operations",
        "Network": "Infrastructure Team",
        "API": "Backend Services",
        "General": "Application Support"
    }

    return routes.get(category, "Application Support")