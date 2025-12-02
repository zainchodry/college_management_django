from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.teacher_dashboard, name="teacher_dashboard"),

    path("approve/<int:app_id>/", views.approve_application, name="approve_application"),
    path("reject/<int:app_id>/", views.reject_application, name="reject_application"),

    path("edit_application/<int:app_id>/", views.edit_application, name="edit_application"),
    path("delete_application/<int:app_id>/", views.delete_application, name="delete_application"),
]
