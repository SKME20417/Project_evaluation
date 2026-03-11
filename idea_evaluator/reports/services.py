# reports/services.py

from reports.models import Report
from ai_engine.orchestrator import generate_full_report


def create_or_update_report(idea):
    """
    Runs AI pipeline and saves results into Report model.
    """

    # mark report as processing
    report, created = Report.objects.get_or_create(idea=idea)
    report.status = "processing"
    report.save()

    # run AI orchestrator
    ai_result = generate_full_report(idea)

    # save outputs
    report.alignment_analysis = ai_result.get("alignment_analysis")
    report.summary_output = ai_result.get("summary_output")
    report.business_evaluation = ai_result.get("business_evaluation")
    report.market_analysis = ai_result.get("market_analysis")


    report.status = "completed"
    report.save()

    return report
