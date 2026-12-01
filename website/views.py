from django.shortcuts import render, get_object_or_404
from curriculum.models import AcademicLevel


def home(request):
    levels = AcademicLevel.objects.filter(is_active=True)

    return render(
        request,
        "website/home.html",
        {"levels": levels}
    )


def course_detail(request, grade):
    level = get_object_or_404(
        AcademicLevel,
        grade=grade,
        is_active=True
    )

    chapters = level.chapters.filter(
        is_published=True
    )

    return render(
        request,
        "website/course.html",
        {
            "level": level,
            "chapters": chapters
        }
    )
