from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Subject
from .serializers import SubjectSerializer


class AllSubjects(APIView):

    def get(self, request):
        # Retrieve all subjects from the database
        subjects = Subject.objects.all()

        # Serialize all subject objects
        serializer = SubjectSerializer(subjects, many=True)

        # Return the serialized data
        return Response(serializer.data)

# Create your views here.
