from django.core.management.base import BaseCommand
from django.db import transaction

from curriculum.models import (
    AcademicLevel,
    AcademicUnit,
    Chapter,
    Curriculum,
)


MASTER_CURRICULUM = [

    (
        "Mathematical and Experimental Foundations",
        [
            "Units, Dimensions and Measurements",
            "Scalars, Vectors and Graphical Analysis",
        ],
    ),

    (
        "Classical Mechanics",
        [
            "Motion and Kinematics",
            "Force and Newton's Laws of Motion",
            "Momentum and Collisions",
            "Circular Motion and Gravitation",
            "Moments, Equilibrium and Centre of Gravity",
            "Work, Energy and Power",
            "Simple Machines",
            "Density and Pressure",
            "Energy Resources and Conservation",
        ],
    ),

    (
        "Thermal Physics",
        [
            "Kinetic Theory and States of Matter",
            "Temperature, Thermal Expansion and Gas Laws",
            "Calorimetry and Changes of State",
            "Transfer of Thermal Energy",
        ],
    ),

    (
        "Oscillations and Waves",
        [
            "Fundamentals of Oscillations and Waves",
            "Sound, Echoes and Resonance",
        ],
    ),

    (
        "Optics",
        [
            "Light - Reflection",
            "Light - Refraction",
            "Lenses and Optical Instruments",
            "Human Eye and the Colourful World",
            "Dispersion and Electromagnetic Spectrum",
        ],
    ),

    (
        "Electricity and Electromagnetism",
        [
            "Electric Charge and Electrostatics",
            "Current Electricity and Electrical Circuits",
            "Electrical Power, Heating and Household Circuits",
            "Magnetic Effects of Electric Current",
            "Electromagnetic Induction, Motors and Generators",
            "Alternating Current and Transformers",
        ],
    ),

    (
        "Modern and Nuclear Physics",
        [
            "Atomic and Nuclear Structure",
            "Radioactivity",
            "Nuclear Fission, Fusion and Applications",
        ],
    ),

    (
        "Space Physics",
        [
            "Astronomy, Stars and the Universe",
        ],
    ),

]


CURRICULA = [
    ("CBSE", "CBSE / NCERT"),
    ("ICSE", "ICSE"),
    ("IGCSE_CORE", "Cambridge IGCSE Core"),
    ("IGCSE_EXTENDED", "Cambridge IGCSE Extended"),
]


class Command(BaseCommand):

    help = "Create the PhysiDive Class 10 master curriculum"

    @transaction.atomic
    def handle(self, *args, **options):

        level = AcademicLevel.objects.get(grade=10)

        chapter_titles = {
            title
            for _, chapters in MASTER_CURRICULUM
            for title in chapters
        }

        existing = Chapter.objects.filter(
            level=level
        ).exclude(
            title__in=chapter_titles
        )

        if existing.exists():
            raise ValueError(
                "Unrecognised Class 10 chapters exist. "
                "Review them before seeding."
            )

        for code, name in CURRICULA:

            Curriculum.objects.get_or_create(
                code=code,
                defaults={
                    "name": name,
                    "is_active": True,
                }
            )

        chapter_order = 1

        for unit_order, (unit_title, chapters) in enumerate(
            MASTER_CURRICULUM, start=1
        ):

            unit, _ = AcademicUnit.objects.get_or_create(
                level=level,
                order=unit_order,
                defaults={
                    "title": unit_title,
                    "is_published": False,
                },
            )

            if unit.title != unit_title:
                raise ValueError(
                    f"Existing unit conflict: {unit_title}"
                )

            for chapter_title in chapters:

                chapter, _ = Chapter.objects.get_or_create(
                    level=level,
                    order=chapter_order,
                    defaults={
                        "unit": unit,
                        "title": chapter_title,
                        "is_published": False,
                    },
                )

                if (
                    chapter.title != chapter_title
                    or chapter.unit_id != unit.pk
                ):
                    raise ValueError(
                        f"Existing chapter conflict: {chapter_title}"
                    )

                chapter_order += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"Unit {unit_order}: {unit_title}"
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nClass 10 master curriculum created."
            )
        )

        self.stdout.write(
            f"Curriculum pathways: {len(CURRICULA)}"
        )

        self.stdout.write(
            f"Academic units: {len(MASTER_CURRICULUM)}"
        )

        self.stdout.write(
            f"Master chapters: {chapter_order - 1}"
        )

