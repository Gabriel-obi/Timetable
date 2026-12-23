from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TimetableEntryForm
from .models import Department, TimetableEntry


DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]


def timetable_list(request):
    entries = TimetableEntry.objects.select_related("course", "department", "venue")

    department_id = request.GET.get("department")
    level = request.GET.get("level")

    if department_id:
        entries = entries.filter(department_id=department_id)
    if level:
        entries = entries.filter(level=level)

    timetable = {
        day: entries.filter(day=day).order_by("start_time", "course__code")
        for day in DAYS
    }

    return render(request, "timetable/timetable_list.html", {
        "timetable": timetable,
        "departments": Department.objects.all(),
        "levels": TimetableEntry.LEVELS,
        "selected_department": department_id,
        "selected_level": level,
    })


@staff_member_required
def timetable_create(request):
    form = TimetableEntryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        entry = form.save(commit=False)
        try:
            entry.full_clean()
            entry.save()
            messages.success(request, "Timetable entry created successfully.")
            return redirect("timetable_list")
        except ValidationError as error:
            form.add_error(None, error)

    return render(request, "timetable/timetable_form.html", {"form": form, "entry": None})


@staff_member_required
def timetable_edit(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    form = TimetableEntryForm(request.POST or None, instance=entry)

    if request.method == "POST" and form.is_valid():
        updated_entry = form.save(commit=False)
        try:
            updated_entry.full_clean()
            updated_entry.save()
            messages.success(request, "Timetable entry updated successfully.")
            return redirect("timetable_list")
        except ValidationError as error:
            form.add_error(None, error)

    return render(request, "timetable/timetable_form.html", {"form": form, "entry": entry})


@staff_member_required
def timetable_delete(request, pk):
    entry = get_object_or_404(TimetableEntry, pk=pk)
    if request.method == "POST":
        entry.delete()
        messages.success(request, "Timetable entry deleted successfully.")
        return redirect("timetable_list")
    return render(request, "timetable/timetable_confirm_delete.html", {"entry": entry})