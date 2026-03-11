from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from ideas.models import Idea
from .services import create_or_update_report


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from ideas.models import Idea
from .tasks import generate_report_task


@api_view(["POST"])
def generate_report_api(request):

    idea_id = request.data.get("idea_id")

    if not idea_id:
        return Response(
            {"error": "idea_id is required"}, status=status.HTTP_400_BAD_REQUEST
        )

    try:
        Idea.objects.get(id=idea_id)
    except Idea.DoesNotExist:
        return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)

    # 🔥 ASYNC CALL
    generate_report_task.delay(idea_id)

    return Response({"message": "Report generation started", "status": "processing"})


from django.shortcuts import render
from ideas.models import Idea
from .models import Report


def report_view(request, idea_id):

    idea = Idea.objects.get(id=idea_id)
    report = Report.objects.filter(idea=idea).first()

    return render(request, "report_view.html", {"idea": idea, "report": report})
