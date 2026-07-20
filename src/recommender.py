def recommend_actions(category):
    """
    Return troubleshooting steps based on ticket category.
    """

    recommendations = {

        "Authentication": [
            "Verify authentication service health",
            "Check user credentials",
            "Review authentication logs"
        ],

        "Payment": [
            "Verify payment gateway",
            "Check transaction logs",
            "Review billing service"
        ],

        "Database": [
            "Check database availability",
            "Review connection pool",
            "Verify query performance"
        ],

        "Network": [
            "Check network latency",
            "Verify DNS configuration",
            "Review firewall rules"
        ],

        "API": [
            "Check API health",
            "Review server logs",
            "Verify downstream services"
        ],

        "General": [
            "Review application logs",
            "Check recent deployments",
            "Escalate if required"
        ]
    }

    return recommendations.get(category, recommendations["General"])