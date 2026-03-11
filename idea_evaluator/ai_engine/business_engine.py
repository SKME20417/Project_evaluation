from .prompts import BUSINESS_PROMPT
from .llm_client import call_llm
from .schemas import BUSINESS_SCHEMA
from .utils import safe_json_parse


def generate_business_evaluation(idea):

    idea_data = {
        "title": idea.title,
        "description": idea.description,
        "context": idea.context,
        "prototype_links": idea.prototype_links,
    }

    prompt = BUSINESS_PROMPT.format(idea_data=idea_data)

    raw_output = call_llm(prompt)

    return safe_json_parse(raw_output, BUSINESS_SCHEMA)
