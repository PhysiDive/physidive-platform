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



# PhysiDive Class 10 Academic Learning Studio

from django.shortcuts import render
from curriculum.models import (
    AcademicLevel,
    AcademicUnit,
    Chapter,
    Curriculum,
)


def class10_studio(request):

    level = AcademicLevel.objects.get(grade=10)

    units = AcademicUnit.objects.filter(
        level=level
    ).prefetch_related("chapters").order_by("order")

    curricula = Curriculum.objects.filter(
        is_active=True
    ).order_by("id")

    context = {
        "level": level,
        "units": units,
        "curricula": curricula,
        "unit_count": units.count(),
        "chapter_count": Chapter.objects.filter(
            level=level
        ).count(),
        "curriculum_count": curricula.count(),
    }

    return render(
        request,
        "website/class10.html",
        context
    )



from django.shortcuts import get_object_or_404
from curriculum.models import Topic


def class10_chapter(request, chapter_id):

    chapter = get_object_or_404(
        Chapter,
        pk=chapter_id,
        level__grade=10
    )

    can_preview = (
        request.user.is_authenticated
        and request.user.is_staff
        and request.user.has_perm(
            "curriculum.view_learningactivity"
        )
    )

    activities = LearningActivity.objects.order_by("order")

    if not can_preview:
        activities = activities.filter(
            is_published=True,
            topic__chapter__is_published=True
        )

    topics = Topic.objects.filter(
        chapter=chapter
    ).order_by("order").prefetch_related(
        Prefetch(
            "activities",
            queryset=activities,
            to_attr="visible_activities"
        )
    )

    return render(
        request,
        "website/chapter.html",
        {
            "chapter": chapter,
            "topics": topics,
        }
    )



import re
from urllib.parse import urlparse, parse_qs

from django.db.models import Prefetch
from django.http import Http404
from curriculum.models import LearningActivity


def youtube_embed_url(url):

    parsed = urlparse(url)
    video_id = None

    if parsed.scheme not in ("https", "http"):
        return ""

    if parsed.hostname in (
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com"
    ):
        video_id = parse_qs(
            parsed.query
        ).get("v", [None])[0]

    elif parsed.hostname == "youtu.be":
        video_id = parsed.path.strip("/")

    if video_id and re.fullmatch(
        r"[A-Za-z0-9_-]{11}", video_id
    ):
        return (
            "https://www.youtube-nocookie.com/embed/"
            + video_id
        )

    return ""


def class10_activity(request, activity_id):

    activity = get_object_or_404(
        LearningActivity.objects.select_related(
            "topic__chapter__unit",
            "topic__chapter__level"
        ),
        pk=activity_id,
        topic__chapter__level__grade=10
    )

    can_preview = (
        request.user.is_authenticated
        and request.user.is_staff
        and request.user.has_perm(
            "curriculum.view_learningactivity"
        )
    )

    visible = LearningActivity.objects.order_by("order")

    if not can_preview:

        if (
            not activity.is_published
            or not activity.topic.chapter.is_published
        ):
            raise Http404("Learning activity unavailable.")

        visible = visible.filter(is_published=True)

    topics = Topic.objects.filter(
        chapter=activity.topic.chapter
    ).order_by("order").prefetch_related(
        Prefetch(
            "activities",
            queryset=visible,
            to_attr="visible_activities"
        )
    )

    return render(
        request,
        "website/activity.html",
        {
            "activity": activity,
            "topics": topics,
            "embed_url": youtube_embed_url(
                activity.video_url
            ),
        }
    )

