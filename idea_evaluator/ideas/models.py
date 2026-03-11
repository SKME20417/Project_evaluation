from django.db import models

# Create your models here.


class Idea(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    context = models.TextField(blank=True, null=True)

    prototype_links = models.JSONField(default=list, blank=True)

    # 🔥 NEW FIELD — structured prototype metadata
    prototype_metadata = models.JSONField(default=list, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
