from django.urls import path
from .views import submit_idea_view
from .views import submit_idea_view, dashboard_view

urlpatterns = [
    path("submit/", submit_idea_view, name="submit_idea"),
    path("dashboard/", dashboard_view),
]
