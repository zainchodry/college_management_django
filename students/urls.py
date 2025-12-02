from django.urls import path
from . import views

urlpatterns = [
    path("admission/", views.admission_view, name="student_admission"),
    path("dashboard/", views.student_dashboard, name="student_dashboard"),
    path("apply-course/", views.apply_for_course, name="student_apply_course"),
]
