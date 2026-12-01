from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Grade
from .serializers import GradeSerializer
from student_app.models import Student
from subject_app.models import Subject


class AllGrades(APIView):

    def post(self, request):
        # Retrieve the student and subject
        student = get_object_or_404(
            Student, id=request.data.get("student_id")
        )
        subject = get_object_or_404(
            Subject, id=request.data.get("subject_id")
        )

        # Create a grade with a starting value of 100
        grade = Grade.objects.create(
            student=student,
            a_subject=subject,
            grade=100.00
        )

        serializer = GradeSerializer(grade)
        return Response(serializer.data, status=201)


class AGrade(APIView):

    def patch(self, request, grade_id):
        # Retrieve the existing grade
        grade = get_object_or_404(Grade, id=grade_id)

        # Validate and update the numeric grade
        serializer = GradeSerializer(
            grade,
            data={"grade": request.data.get("grade")},
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    def delete(self, request, grade_id):
        # Retrieve and delete the grade
        grade = get_object_or_404(Grade, id=grade_id)
        grade.delete()

        return Response(status=204)



