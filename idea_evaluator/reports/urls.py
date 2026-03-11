from django.urls import path
from .views import generate_report_api
from .views import generate_report_api, report_view

urlpatterns = [
    path("generate-report/", generate_report_api, name="generate_report_api"),
    path("view/<int:idea_id>/", report_view),
]
