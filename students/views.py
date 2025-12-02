from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import AdmissionForm
from .models import StudentProfile, CourseApplication
from courses.models import Course

@login_required
def admission_view(request):
    if StudentProfile.objects.filter(user=request.user).exists():
        return redirect("student_dashboard")

    form = AdmissionForm()

    if request.method == "POST":
        form = AdmissionForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect("student_dashboard")

    return render(request, "admission_form.html", {"form": form})


@login_required
def student_dashboard(request):
    profile = StudentProfile.objects.filter(user=request.user).first()
    applications = CourseApplication.objects.filter(student=profile)

    return render(request, "student_dashboard.html", {
        "profile": profile,
        "applications": applications
    })


@login_required
def apply_for_course(request):
    profile = StudentProfile.objects.filter(user=request.user).first()
    if not profile:
        return redirect("student_dashboard")

    courses = Course.objects.all()

    if request.method == "POST":
        course_id = request.POST.get("course_id")
        CourseApplication.objects.create(student=profile, course_id=course_id)
        return redirect("student_dashboard")

    return render(request, "apply_course.html", {"courses": courses})
