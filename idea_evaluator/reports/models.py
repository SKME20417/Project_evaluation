from django.db import models

# Create your models here.

from django.db import models
from ideas.models import Idea


class Report(models.Model):
    idea = models.OneToOneField(Idea, on_delete=models.CASCADE)

    # AI Outputs (Structured JSON)
    summary_output = models.JSONField(blank=True, null=True)
    business_evaluation = models.JSONField(blank=True, null=True)
    market_analysis = models.JSONField(blank=True, null=True)
    status = models.CharField(max_length=50, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    alignment_analysis = models.JSONField(blank=True, null=True)

    def __str__(self):
        return f"Report for {self.idea.title}"
