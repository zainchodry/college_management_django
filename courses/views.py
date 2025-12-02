from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Course

@login_required
def course_list(request):
    courses = Course.objects.all().order_by("-id")
    return render(request, "course_list.html", {"courses": courses})


@login_required
def add_course(request):
    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")

        Course.objects.create(name=name, description=description)
        return redirect("course_list")

    return render(request, "course_form.html")


@login_required
def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == "POST":
        course.name = request.POST.get("name")
        course.description = request.POST.get("description")
        course.save()
        return redirect("course_list")

    return render(request, "course_form.html", {"course": course})


@login_required
def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return redirect("course_list")
