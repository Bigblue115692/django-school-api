import re
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator


# CUSTOM VALIDATORS

# Ensures the name follows the First M. Last format
def validate_name_format(value):
    if not re.fullmatch(r"[A-Za-z]+ [A-Za-z]\. [A-Za-z]+", value):
        raise ValidationError(
            'Name must be in the format "First Middle Initial. Last"'
        )


# Ensures the email ends with @school.com
def validate_school_email(value):
    if not value.endswith("@school.com"):
        raise ValidationError(
            'Invalid school email format. Please use an email ending with "@school.com".'
        )


# Ensures the locker combination follows the 12-12-12 format
def validate_combination_format(value):
    if not re.fullmatch(r"[0-9]{2}-[0-9]{2}-[0-9]{2}", value):
        raise ValidationError(
            'Combination must be in the format "12-12-12"'
        )


# STUDENT MODEL

class Student(models.Model):
    name = models.CharField(
        max_length=100,
        validators=[validate_name_format]
    )

    student_email = models.EmailField(
        unique=True,
        validators=[validate_school_email]
    )

    personal_email = models.EmailField(
        unique=True,
        blank=True,
        null=True
    )

    locker_number = models.IntegerField(
        unique=True,
        default=110,
        validators=[MinValueValidator(1), MaxValueValidator(200)]
    )

    locker_combination = models.CharField(
        max_length=8,
        default="12-12-12",
        validators=[validate_combination_format]
    )

    good_student = models.BooleanField(default=True)
    
    # Establish a many-to-many relationship with Subject
    subjects = models.ManyToManyField(
        "subject_app.Subject",
        related_name="students"
    )
    # Add a subject to the student's schedule
    def add_subject(self, subject_id):
        if self.subjects.count() >= 7:
            raise ValidationError(
             "This students class schedule is full!"
        )

        self.subjects.add(subject_id)


    # Remove a subject from the student's schedule
    def remove_subject(self, subject_id):
        if self.subjects.count() == 0:
            raise ValidationError(
                "This students class schedule is empty!"
            )

        self.subjects.remove(subject_id)

    # Returns student information as a string
    def __str__(self):
        return f"{self.name} - {self.student_email} - {self.locker_number}"

    # Updates the student's locker number
    def locker_reassignment(self, new_locker_number):
        self.locker_number = new_locker_number
        self.save()

    # Updates the student's status
    def student_status(self, status):
        self.good_student = status
        self.save()

