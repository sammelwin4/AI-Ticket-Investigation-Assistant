import os


def list_reports():

    report_folder = "reports"

    if not os.path.exists(report_folder):
        print("\nNo reports have been generated yet.")
        return

    reports = os.listdir(report_folder)

    if not reports:
        print("\nNo reports available.")
        return

    print("\nGenerated Reports")
    print("-" * 40)

    for report in reports:
        print(report)