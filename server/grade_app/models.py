from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Grade(models.Model):

    # Grade between 0 and 100
    grade = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=100,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )

    # Connect the grade to a subject
    a_subject = models.ForeignKey(
        "subject_app.Subject",
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    # Connect the grade to a student
    student = models.ForeignKey(
        "student_app.Student",
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
