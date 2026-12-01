from django.urls import path
from .views import AllGrades, AGrade

urlpatterns = [
    path('', AllGrades.as_view(), name='all_grades'),
    path('<int:grade_id>/', AGrade.as_view(), name='a_grade'),
]