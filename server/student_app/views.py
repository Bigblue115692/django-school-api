from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializers import StudentAllSerializer
from django.shortcuts import get_object_or_404
from subject_app.models import Subject


class AllStudents(APIView):

    def get(self, request):
        # Retrieve all students from the database
        students = Student.objects.all()

        # Serialize all student objects
        serializer = StudentAllSerializer(students, many=True)

        # Return the serialized data as an API response
        return Response(serializer.data)
    
    def post(self, request):
        # Generate an available student email
        number = 1
        while Student.objects.filter(
            student_email=f"student{number}@school.com"
        ).exists():
            number += 1

        # Find an available locker
        locker = 1
        while Student.objects.filter(locker_number=locker).exists():
            locker += 1

        if locker > 200:
            return Response({"error": "No available lockers"}, status=400)

        # Create a student with default information
        student = Student.objects.create(
            name="New A. Student",
            student_email=f"student{number}@school.com",
            locker_number=locker
        )

        serializer = StudentAllSerializer(student)
        return Response(serializer.data, status=201)
    
class AStudent(APIView):

    def get(self, request, student_id):

        # Retrieve one student by ID or return 404
        student = get_object_or_404(Student, id=student_id)

        # Serialize the individual student
        serializer = StudentAllSerializer(student)

        # Return the student's data
        return Response(serializer.data)
    
    def patch(self, request, student_id):
        student = get_object_or_404(Student, id=student_id)

        serializer = StudentAllSerializer(
            student, data=request.data, partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)
    
    def delete(self, request, student_id):
        student = get_object_or_404(Student, id=student_id)
        student.delete()
        return Response(status=204)
    
class StudentSubjects(APIView):
    def post(self, request, student_id, subject_id):
        student = get_object_or_404(Student, id=student_id)
        subject = get_object_or_404(Subject, id=subject_id)

        student.subjects.add(subject)

        serializer = StudentAllSerializer(student)
        return Response(serializer.data)

