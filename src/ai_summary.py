def generate_ai_summary(ticket, category, severity, team, root_analysis):

    summary = f"""
================ AI Investigation Summary ================

Ticket ID : {ticket['ticket_id']}
Title     : {ticket['title']}

This incident has been classified as a {category} issue.

Current Severity:
{ticket['severity']}

Predicted Severity:
{severity}

Likely Root Cause:
{root_analysis['root_cause']}

Business Impact:
{root_analysis['impact']}

Recommended Team:
{team}

AI Recommendation:

Based on the investigation, the incident appears to be
related to {root_analysis['root_cause'].lower()}.

Immediate attention should be given to the affected
service. Review logs, verify service health,
and monitor system recovery after corrective actions.

===========================================================
"""

    return summary