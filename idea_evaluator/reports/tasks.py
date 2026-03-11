from celery import shared_task
from ideas.models import Idea
from .services import create_or_update_report


@shared_task
def generate_report_task(idea_id):
    idea = Idea.objects.get(id=idea_id)
    create_or_update_report(idea)
