from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from students.models import CourseApplication, StudentProfile
from courses.models import Course

@login_required
def teacher_dashboard(request):
    applications = CourseApplication.objects.all().order_by("-applied_date")
    courses = Course.objects.all()

    return render(request, "teacher_dashboard.html", {
        "applications": applications,
        "courses": courses
    })


@login_required
def approve_application(request, app_id):
    application = get_object_or_404(CourseApplication, id=app_id)
    application.status = "approved"
    application.save()
    return redirect("teacher_dashboard")


@login_required
def reject_application(request, app_id):
    application = get_object_or_404(CourseApplication, id=app_id)
    application.status = "rejected"
    application.save()
    return redirect("teacher_dashboard")


@login_required
def edit_application(request, app_id):
    application = get_object_or_404(CourseApplication, id=app_id)
    courses = Course.objects.all()

    if request.method == "POST":
        course_id = request.POST.get("course_id")
        application.course_id = course_id
        application.save()
        return redirect("teacher_dashboard")

    return render(request, "edit_application.html", {
        "application": application,
        "courses": courses
    })


@login_required
def delete_application(request, app_id):
    application = get_object_or_404(CourseApplication, id=app_id)
    application.delete()
    return redirect("teacher_dashboard")
