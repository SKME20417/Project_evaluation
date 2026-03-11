from .prompts import ALIGNMENT_PROMPT
from .llm_client import call_llm
from .schemas import ALIGNMENT_SCHEMA
from .utils import safe_json_parse


def generate_alignment_analysis(idea):

    idea_data = {
        "title": idea.title,
        "description": idea.description,
        "context": idea.context,
    }

    prototype_metadata = idea.prototype_metadata

    prompt = ALIGNMENT_PROMPT.format(
        idea_data=idea_data, prototype_metadata=prototype_metadata
    )

    raw_output = call_llm(prompt)

    return safe_json_parse(raw_output, ALIGNMENT_SCHEMA)
