from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializers import StudentAllSerializer


class AllStudents(APIView):

    def get(self, request):
        # Retrieve all students from the database
        students = Student.objects.all()

        # Serialize all student objects
        serializer = StudentAllSerializer(students, many=True)

        # Return the serialized data as an API response
        return Response(serializer.data)

