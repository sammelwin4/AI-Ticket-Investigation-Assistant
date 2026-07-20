def predict_severity(ticket):
    """
    Predict incident severity.
    """

    text = (ticket["title"] + " " + ticket["description"]).lower()

    if "503" in text or "database" in text:
        return "SEV-1"

    elif "401" in text or "timeout" in text:
        return "SEV-2"

    elif "latency" in text:
        return "SEV-3"

    return "SEV-4"