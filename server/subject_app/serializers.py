from rest_framework import serializers
from django.db.models import Avg
from .models import Subject
from grade_app.models import Grade


class SubjectSerializer(serializers.ModelSerializer):

    students = serializers.SerializerMethodField()
    grade_average = serializers.SerializerMethodField()

    # Count all students enrolled in the subject
    def get_students(self, obj):
        return obj.students.count()

    # Calculate the average grade for the subject
    def get_grade_average(self, obj):
        average = Grade.objects.filter(
            a_subject=obj
        ).aggregate(Avg("grade"))["grade__avg"]

        return round(float(average), 2) if average is not None else 0

    class Meta:
        model = Subject
        fields = [
            "subject_name",
            "professor",
            "students",
            "grade_average"
        ]