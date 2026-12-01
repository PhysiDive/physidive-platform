from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class AcademicLevel(models.Model):
    grade = models.PositiveSmallIntegerField(
        unique=True,
        validators=[
            MinValueValidator(8),
            MaxValueValidator(12)
        ]
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["grade"]

    def __str__(self):
        return f"Class {self.grade}"


class Chapter(models.Model):
    level = models.ForeignKey(
        AcademicLevel,
        on_delete=models.CASCADE,
        related_name="chapters"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=1)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["level", "order"]
        constraints = [
            models.UniqueConstraint(
                fields=["level", "order"],
                name="unique_chapter_order"
            )
        ]

    def __str__(self):
        return f"{self.level} - {self.title}"


class Topic(models.Model):
    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE,
        related_name="topics"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["chapter", "order"]
        constraints = [
            models.UniqueConstraint(
                fields=["chapter", "order"],
                name="unique_topic_order"
            )
        ]

    def __str__(self):
        return self.title


class LearningSession(models.Model):
    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    title = models.CharField(max_length=200)
    learning_objectives = models.TextField(blank=True)
    lecture_content = models.TextField(blank=True)
    video_url = models.URLField(blank=True)
    estimated_minutes = models.PositiveIntegerField(default=30)
    order = models.PositiveIntegerField(default=1)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["topic", "order"]
        constraints = [
            models.UniqueConstraint(
                fields=["topic", "order"],
                name="unique_session_order"
            )
        ]

    def __str__(self):
        return self.title
