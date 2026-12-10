from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.dateparse import parse_date

from .forms import StudentForm
from .models import Attendance, Student

def read_date(text):
    """Turn '2026-01-31' into a date. Return None if empty or invalid."""
    try:
        return parse_date(text or "")
    except ValueError:
        return None

def percentage(present, total):
    return round(present * 100 / total, 2) if total else 0

@login_required
def dashboard(request):
    date = read_date(request.GET.get("date")) or timezone.localdate()
    records = Attendance.objects.filter(date=date)
    return render(request, "dashboard.html", {
        "date": date,
        "total": Student.objects.count(),
        "present": records.filter(status="P").count(),
        "absent": records.filter(status="A").count(),
    })

@login_required
def student_list(request):
    return render(request, "student_list.html", {"students": Student.objects.all()})

@login_required
def student_form(request, pk=None):
    # pk is empty when adding, and filled when editing
    student = get_object_or_404(Student, pk=pk) if pk else None
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, "Student saved.")
        return redirect("student_list")
    return render(request, "student_form.html", {"form": form, "title": "Edit student" if pk else "Add student"})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted.")
        return redirect("student_list")
    return render(request, "confirm_delete.html", {"student": student})

@login_required
def attendance(request):
    today = timezone.localdate()
    date = read_date(request.POST.get("date") or request.GET.get("date")) or today
    if date > today:
        messages.error(request, "You cannot mark a future date. Showing today.")
        return redirect("attendance")
    students = Student.objects.all()
    if request.method == "POST":
        for student in students:
            status = request.POST.get(f"status_{student.id}")
            if status in ("P", "A"):
                # updates the old record if it exists, so no duplicates
                Attendance.objects.update_or_create(student=student, date=date, defaults={"status": status})
        messages.success(request, f"Attendance saved for {date:%d %b %Y}.")
        return redirect(f"{request.path}?date={date}")
    saved = dict(Attendance.objects.filter(date=date).values_list("student_id", "status"))
    for student in students:
        student.status = saved.get(student.id, "P")
        student.is_saved = student.id in saved
    return render(request, "attendance.html", {"students": students, "date": date, "today": today})

@login_required
def report(request):
    start = read_date(request.GET.get("start"))
    end = read_date(request.GET.get("end"))
    in_range = Q()
    if start:
        in_range &= Q(records__date__gte=start)
    if end:
        in_range &= Q(records__date__lte=end)
    students = Student.objects.annotate(
        total=Count("records", filter=in_range),
        present=Count("records", filter=in_range & Q(records__status="P")),
    ).order_by("roll_number")
    for s in students:
        s.absent = s.total - s.present
        s.percent = percentage(s.present, s.total)
    return render(request, "report.html", {"students": students, "start": start, "end": end})

@login_required
def student_report(request, pk):
    student = get_object_or_404(Student, pk=pk)
    start = read_date(request.GET.get("start"))
    end = read_date(request.GET.get("end"))
    records = student.records.all()
    if start:
        records = records.filter(date__gte=start)
    if end:
        records = records.filter(date__lte=end)
    total = records.count()
    present = records.filter(status="P").count()
    return render(request, "student_report.html", {
        "student": student, "records": records, "start": start, "end": end,
        "total": total, "present": present, "absent": total - present,
        "percent": percentage(present, total),
    })
