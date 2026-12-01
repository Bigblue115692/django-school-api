from django.urls import path
from .views import AllStudents

urlpatterns = [
    path('', AllStudents.as_view(), name='all_students'),
    path('<int:student_id>/', AStudent.as_view(), name='a_students')
]