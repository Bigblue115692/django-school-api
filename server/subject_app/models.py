from django.db import models
from django.core.exceptions import ValidationError
import re


# Validate the subject name
def validate_subject_format(value):
    if value != value.title():
        raise ValidationError(
            "Subject must be in title case format."
        )


# Validate the professor's name
def validate_professor_name(value):
    if not re.fullmatch(r"Professor [A-Z][a-z]+", value):
        raise ValidationError(
            'Professor name must be in the format "Professor Adam".'
        )


class Subject(models.Model):

    # Database fields
    subject_name = models.CharField(
        max_length=100,
        unique=True,
        validators=[validate_subject_format]
    )

    professor = models.CharField(
        max_length=100,
        default="Professor Cahan",
        validators=[validate_professor_name]
    )

    # String representation of the subject
    def __str__(self):
        return f"{self.subject_name} - {self.professor} - {self.students.count()}"

    # Add a student to the subject
    def add_a_student(self, student_id):
        if self.students.count() >= 30:
            raise ValidationError("This subject is full!")

        self.students.add(student_id)

    # Remove a student and their associated grade
    def drop_a_student(self, student_id):
        from grade_app.models import Grade

        if self.students.count() == 0:
            raise ValidationError("This subject is empty!")

        self.students.remove(student_id)

        Grade.objects.filter(
            student_id=student_id,
            a_subject=self
        ).delete()
    
