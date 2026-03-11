from django.shortcuts import render
from reports.models import Report

# Create your views here.
import json
from django.shortcuts import render, redirect
from .models import Idea
from reports.tasks import generate_report_task


def submit_idea_view(request):

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        context = request.POST.get("context")
        prototype_metadata = request.POST.get("prototype_metadata")

        try:
            prototype_metadata = json.loads(prototype_metadata)
        except:
            prototype_metadata = []

        idea = Idea.objects.create(
            title=title,
            description=description,
            context=context,
            prototype_metadata=prototype_metadata,
        )
        # 🔥 AUTO TRIGGER ASYNC REPORT GENERATION
        generate_report_task.delay(idea.id)

        return redirect("/ideas/dashboard/")

    return render(request, "submit_idea.html")


def dashboard_view(request):

    ideas = Idea.objects.all().order_by("-created_at")

    data = []

    for idea in ideas:
        report = Report.objects.filter(idea=idea).first()

        data.append({"idea": idea, "report": report})

    return render(request, "dashboard.html", {"ideas": data})
