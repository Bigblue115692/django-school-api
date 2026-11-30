from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["name", "student_email", "locker_number"]

#which model am i serializing? and which fields am i serializing?
class StudentAllSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            "name",
            "student_email",
            "personal_email",
            "locker_number",
            "locker_combination",
            "good_student",
            "subjects"
        ]