import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "idea_evaluator.settings")

app = Celery("idea_evaluator")

app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
