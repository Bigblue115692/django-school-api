from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializers import StudentAllSerializer
from django.shortcuts import get_object_or_404


class AllStudents(APIView):

    def get(self, request):
        # Retrieve all students from the database
        students = Student.objects.all()

        # Serialize all student objects
        serializer = StudentAllSerializer(students, many=True)

        # Return the serialized data as an API response
        return Response(serializer.data)
    
class AStudent(APIView):

    def get(self, request, student_id):

        # Retrieve one student by ID or return 404
        student = get_object_or_404(Student, id=student_id)

        # Serialize the individual student
        serializer = StudentAllSerializer(student)

        # Return the student's data
        return Response(serializer.data)

