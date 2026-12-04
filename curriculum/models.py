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

    unit = models.ForeignKey(
        "AcademicUnit",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="chapters"
    )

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



# Multi-curriculum academic architecture

class Curriculum(models.Model):

    name = models.CharField(max_length=150)

    code = models.CharField(
        max_length=30,
        unique=True
    )

    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class AcademicUnit(models.Model):

    level = models.ForeignKey(
        AcademicLevel,
        on_delete=models.CASCADE,
        related_name="academic_units"
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    order = models.PositiveIntegerField(default=1)

    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["order"]
        unique_together = ("level", "order")

    def __str__(self):
        return f"Class {self.level.grade} - {self.title}"


class CurriculumMapping(models.Model):

    curriculum = models.ForeignKey(
        Curriculum,
        on_delete=models.CASCADE,
        related_name="chapter_mappings"
    )

    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE,
        related_name="curriculum_mappings"
    )

    syllabus_reference = models.CharField(
        max_length=200,
        blank=True
    )

    syllabus_version = models.CharField(
        max_length=50,
        default="2026-27"
    )

    coverage = models.CharField(
        max_length=20,
        choices=[
            ("core", "Core syllabus"),
            ("partial", "Partial coverage"),
            ("formative", "Formative learning"),
            ("enrichment", "Enrichment"),
        ],
        default="core"
    )

    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["order"]
        unique_together = (
            "curriculum",
            "chapter",
            "syllabus_version"
        )

    def __str__(self):
        return f"{self.curriculum.code} - {self.chapter.title}"



# Independent academic learning activities

class LearningActivity(models.Model):

    ACTIVITY_TYPES = [
        ("video", "Video lecture"),
        ("reading", "Conceptual reading"),
        ("pdf", "PDF notes"),
        ("example", "Worked examples"),
        ("practice", "Practice questions"),
        ("simulation", "Interactive simulation"),
        ("laboratory", "Virtual laboratory"),
        ("assessment", "Assessment"),
    ]

    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE,
        related_name="activities"
    )

    title = models.CharField(max_length=250)

    activity_type = models.CharField(
        max_length=30,
        choices=ACTIVITY_TYPES
    )

    description = models.TextField(blank=True)

    content = models.TextField(blank=True)

    video_url = models.URLField(blank=True)

    resource_url = models.URLField(blank=True)

    estimated_minutes = models.PositiveIntegerField(
        default=5
    )

    order = models.PositiveIntegerField(default=1)

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["order"]
        unique_together = ("topic", "order")

    def __str__(self):
        return self.title

