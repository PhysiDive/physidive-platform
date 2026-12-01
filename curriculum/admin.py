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
