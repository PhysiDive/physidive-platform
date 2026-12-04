from django.urls import path
from . import views

app_name = "website"

from .views import class10_studio

from .views import class10_chapter

from .views import class10_activity

urlpatterns = [

    path(
        "courses/10/activity/<int:activity_id>/",
        class10_activity,
        name="class10_activity"
    ),


    path(
        "courses/10/chapter/<int:chapter_id>/",
        class10_chapter,
        name="class10_chapter"
    ),


    path(
        "courses/10/",
        class10_studio,
        name="class10_studio"
    ),

    path("", views.home, name="home"),
    path(
        "courses/<int:grade>/",
        views.course_detail,
        name="course_detail"
    ),
]
