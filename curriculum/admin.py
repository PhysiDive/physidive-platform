from django.contrib import admin
from .models import AcademicLevel, Chapter, Topic, LearningSession


@admin.register(AcademicLevel)
class AcademicLevelAdmin(admin.ModelAdmin):
    list_display = ("grade", "title", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title",)


@admin.register(Chapter)
class ChapterAdmin(admin.ModelAdmin):
    list_display = ("title", "level", "order", "is_published")
    list_filter = ("level", "is_published")
    search_fields = ("title", "description")


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ("title", "chapter", "order")
    list_filter = ("chapter__level",)
    search_fields = ("title", "description")


@admin.register(LearningSession)
class LearningSessionAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "topic",
        "estimated_minutes",
        "is_published"
    )
    list_filter = ("is_published", "topic__chapter__level")
    search_fields = ("title", "learning_objectives")
    readonly_fields = ("created_at", "updated_at")


# Multi-curriculum administration

from .models import Curriculum, AcademicUnit, CurriculumMapping


@admin.register(Curriculum)
class CurriculumAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "code",
        "is_active"
    )

    search_fields = ("name", "code")


@admin.register(AcademicUnit)
class AcademicUnitAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "level",
        "order",
        "is_published"
    )

    list_filter = ("level", "is_published")

    search_fields = ("title",)


@admin.register(CurriculumMapping)
class CurriculumMappingAdmin(admin.ModelAdmin):

    list_display = (
        "curriculum",
        "chapter",
        "syllabus_version",
        "coverage",
        "order"
    )

    list_filter = (
        "curriculum",
        "coverage",
        "syllabus_version"
    )

    search_fields = (
        "chapter__title",
        "syllabus_reference"
    )



from .models import LearningActivity


@admin.register(LearningActivity)
class LearningActivityAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "topic",
        "activity_type",
        "order",
        "estimated_minutes",
        "is_published",
    )

    list_filter = (
        "activity_type",
        "is_published",
        "topic__chapter__level",
    )

    search_fields = (
        "title",
        "topic__title",
        "topic__chapter__title",
    )

    autocomplete_fields = ()

    list_per_page = 30

