from django.urls import path
from .views import AllStudents, Astudent,StudentSubjects

urlpatterns = [
    path('', AllStudents.as_view(), name='all_students'),
    path('<int:student_id>/', AStudent.as_view(), name='a_students'),
    path('<int:student_id>/subjects/<int:subject_id>/', StudentSubjects.as_view(), name='student_subjects'),
]