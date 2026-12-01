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
    
    def post(self, request):
        number = 1

        while Subject.objects.filter(
         subject_name=f"Subject {number}"
        ).exists():
            number += 1

        subject = Subject.objects.create(
            subject_name=f"Subject {number}"
        )

        serializer = SubjectSerializer(subject)
        return Response(serializer.data, status=201)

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
    
    def patch(self, request, subject_name):
        subject = get_object_or_404(
            Subject, subject_name__iexact=subject_name
        )
        serializer = SubjectSerializer(
            subject, data=request.data, partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, subject_name):
        subject = get_object_or_404(
            Subject, subject_name__iexact=subject_name
        )
        subject.delete()
        return Response(status=204)

# Create your views here.
