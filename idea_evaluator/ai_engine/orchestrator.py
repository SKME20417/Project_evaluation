from .alignment_engine import generate_alignment_analysis
from .summary_engine import generate_summary
from .business_engine import generate_business_evaluation
from .market_engine import generate_market_analysis


def generate_full_report(idea):

    # 🔥 STEP 1 — Alignment Analysis
    alignment = generate_alignment_analysis(idea)

    # 🔥 STEP 2 — Other Engines
    summary = generate_summary(idea)
    business = generate_business_evaluation(idea)
    market = generate_market_analysis(idea)

    return {
        "alignment_analysis": alignment,
        "summary_output": summary,
        "business_evaluation": business,
        "market_analysis": market,
    }
