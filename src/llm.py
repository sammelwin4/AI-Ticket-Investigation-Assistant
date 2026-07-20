import ollama


def generate_llm_summary(ticket, category, severity, team, root_analysis):
    """
    Generate an AI-powered investigation summary using Ollama.
    """

    prompt = f"""
You are an AWS Support Engineer.

Analyze the following support incident.

Ticket ID:
{ticket['ticket_id']}

Title:
{ticket['title']}

Description:
{ticket['description']}

Category:
{category}

Predicted Severity:
{severity}

Suggested Team:
{team}

Likely Root Cause:
{root_analysis['root_cause']}

Business Impact:
{root_analysis['impact']}

Generate a professional investigation summary with the following sections:

1. Executive Summary
2. Technical Analysis
3. Business Impact
4. Recommended Resolution
5. Preventive Measures

Keep the response concise (under 250 words).
"""

    try:

        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception:

        return (
            "AI investigation summary unavailable.\n"
            "Ensure Ollama is installed and the llama3 model is running."
        )