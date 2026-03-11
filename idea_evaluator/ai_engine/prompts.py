SUMMARY_PROMPT = """
You must return ONLY valid JSON.

Format:
{
  "core_idea": "",
  "implementation_overview": "",
  "prototype_maturity": ""
}

Idea Data:
{idea_data}
"""


BUSINESS_PROMPT = """
You must return ONLY valid JSON.

Format:
{
  "business_value": "",
  "scalability": "",
  "risks": "",
  "future_scope": ""
}

Idea Data:
{idea_data}
"""


MARKET_PROMPT = """
You must return ONLY valid JSON.

Format:
{
  "target_market": "",
  "market_potential": "",
  "sales_positioning": ""
}

Idea Data:
{idea_data}
"""

ALIGNMENT_PROMPT = """
You must return ONLY valid JSON.

Compare the IDEA and PROTOTYPE METADATA.

Evaluate:
- alignment_score (0 to 100)
- implemented_features
- missing_features
- prototype_maturity

Format:
{
  "alignment_score": 0,
  "implemented_features": [],
  "missing_features": [],
  "prototype_maturity": ""
}

IDEA:
{idea_data}

PROTOTYPE METADATA:
{prototype_metadata}
"""
