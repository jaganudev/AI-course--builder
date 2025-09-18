from django.shortcuts import render
from .ai_helper import generate_topic_content
from .models import CourseTopic


def home(request):
    """Landing page"""
    return render(request, "course/home.html")


def create_topic(request):
    topic = request.GET.get("topic")
    content = None

    if topic:
        try:
            content = generate_topic_content(topic)

            # ✅ If topic exists, update it; otherwise create new
            CourseTopic.objects.update_or_create(
                title=topic,
                defaults={"content": content}
            )

        except Exception as e:
            content = f"⚠️ Error while generating: {str(e)}"

    return render(request, "course/generate.html", {"topic": topic, "content": content})
