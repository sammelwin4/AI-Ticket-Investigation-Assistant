from src.ticket_loader import load_tickets
from src.search import find_ticket
from src.utils import display_ticket
from src.classifier import classify_ticket
from src.knowledge_base import get_category_info
from src.reporter import generate_report
from src.logger import logger

from src.menu import show_menu
from src.report_viewer import list_reports
from src.dashboard import show_dashboard
from src.history import save_history, view_history

from src.llm import generate_llm_summary


def investigate_ticket(tickets):

    ticket_id = input("\nEnter Ticket ID: ").strip()

    logger.info(f"Searching for Ticket ID: {ticket_id}")

    ticket = find_ticket(ticket_id, tickets)

    if not ticket:
        print("\n❌ Ticket not found.")
        logger.warning(f"Ticket {ticket_id} not found")
        return

    logger.info(f"Ticket {ticket['ticket_id']} found")

    display_ticket(ticket)

    # -----------------------------------------
    # Classification
    # -----------------------------------------

    category = classify_ticket(ticket)

    logger.info(f"Category identified: {category}")

    category_info = get_category_info(category)

    predicted_severity = category_info["severity"]
    team = category_info["team"]
    actions = category_info["actions"]

    root_analysis = {
        "root_cause": category_info["root_cause"],
        "confidence": category_info["confidence"],
        "impact": category_info["impact"],
        "next_action": category_info["next_action"]
    }

    print("\n")
    print("=" * 60)
    print("          Ticket Investigation")
    print("=" * 60)

    print(f"Issue Category     : {category}")
    print(f"Current Severity   : {ticket['severity']}")
    print(f"Predicted Severity : {predicted_severity}")
    print(f"Suggested Team     : {team}")

    print("\nRecommended Actions")

    for i, action in enumerate(actions, start=1):
        print(f"{i}. {action}")

    print("\n")
    print("=" * 60)
    print("          Root Cause Analysis")
    print("=" * 60)

    print(f"Likely Root Cause : {root_analysis['root_cause']}")
    print(f"Confidence        : {root_analysis['confidence']}")
    print(f"Business Impact   : {root_analysis['impact']}")
    print(f"Next Action       : {root_analysis['next_action']}")

    print("=" * 60)

    # -----------------------------------------
    # AI Investigation
    # -----------------------------------------

    print("\n")
    print("=" * 60)
    print("      AI Investigation Assistant")
    print("=" * 60)

    llm_summary = "AI Summary not available."

    try:

        llm_summary = generate_llm_summary(
            ticket,
            category,
            predicted_severity,
            team,
            root_analysis
        )

        print("\nAI Summary:\n")
        print(llm_summary)

    except Exception as e:

        print("Unable to connect to Ollama.")
        print(f"Error: {e}")

    print("=" * 60)

    # -----------------------------------------
    # Save History FIRST
    # -----------------------------------------

    save_history(
        ticket,
        category,
        predicted_severity,
        team
    )

    logger.info("History saved successfully")

    # -----------------------------------------
    # Generate Report
    # -----------------------------------------

    report_file = generate_report(
        ticket,
        category,
        predicted_severity,
        team,
        actions,
        root_analysis,
        llm_summary
    )

    logger.info(f"Report generated: {report_file}")

    print(f"\n📄 Investigation report saved to: {report_file}")


def main():

    logger.info("Application Started")

    tickets = load_tickets()

    logger.info(f"{len(tickets)} tickets loaded successfully")

    while True:

        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            investigate_ticket(tickets)

        elif choice == "2":

            list_reports()

        elif choice == "3":

            show_dashboard()

        elif choice == "4":

            view_history()

        elif choice == "5":

            print("\n👋 Thank you for using Ticket Investigation Assistant!")

            logger.info("Application Closed")

            break

        else:

            print("\n❌ Invalid choice.")


if __name__ == "__main__":
    main()