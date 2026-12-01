from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Subject
from .serializers import SubjectSerializer
from django.shortcuts import get_object_or_404

class AllSubjects(APIView):

    def get(self, request):
        # Retrieve all subjects from the database
        subjects = Subject.objects.all()

        # Serialize all subject objects
        serializer = SubjectSerializer(subjects, many=True)

        # Return the serialized data
        return Response(serializer.data)

class ASubject(APIView):

    def get(self, request, subject_name):

        # Retrieve a specific subject or return 404
        subject = get_object_or_404(
            Subject, subject_name__iexact=subject_name
        )

        # Serialize the subject
        serializer = SubjectSerializer(subject)

        # Return the subject's data
        return Response(serializer.data)

# Create your views here.
