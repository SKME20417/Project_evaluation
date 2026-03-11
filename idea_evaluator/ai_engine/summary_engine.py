from .prompts import SUMMARY_PROMPT
from .llm_client import call_llm
from .schemas import SUMMARY_SCHEMA
from .utils import safe_json_parse


def generate_summary(idea):

    idea_data = {
        "title": idea.title,
        "description": idea.description,
        "context": idea.context,
        "prototype_links": idea.prototype_links,
    }

    prompt = SUMMARY_PROMPT.format(idea_data=idea_data)

    raw_output = call_llm(prompt)

    return safe_json_parse(raw_output, SUMMARY_SCHEMA)
