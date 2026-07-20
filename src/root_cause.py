def analyze_root_cause(category):
    """
    Returns root cause analysis based on ticket category.
    """

    analysis = {
        "Authentication": {
            "root_cause": "Authentication service timeout",
            "confidence": "95%",
            "impact": "Users are unable to log in",
            "next_action": "Verify authentication service and review authentication logs."
        },

        "Payment": {
            "root_cause": "Payment gateway/database timeout",
            "confidence": "93%",
            "impact": "Customers cannot complete payments",
            "next_action": "Check payment gateway status and database connectivity."
        },

        "Database": {
            "root_cause": "Database connection failure",
            "confidence": "91%",
            "impact": "Backend services cannot access data",
            "next_action": "Review database health, connection pool, and slow queries."
        },

        "Network": {
            "root_cause": "High network latency",
            "confidence": "90%",
            "impact": "Application response time is degraded",
            "next_action": "Check DNS, firewall, and network metrics."
        },

        "API": {
            "root_cause": "Downstream API unavailable",
            "confidence": "92%",
            "impact": "Service requests are failing",
            "next_action": "Verify API health and downstream dependencies."
        },

        "General": {
            "root_cause": "Unknown issue",
            "confidence": "70%",
            "impact": "Further investigation required",
            "next_action": "Review application logs and escalate if necessary."
        }
    }

    return analysis.get(category, analysis["General"])