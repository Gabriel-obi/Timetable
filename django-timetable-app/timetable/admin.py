from django.contrib import admin

from .models import Course, Department, TimetableEntry, Venue


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "department")
    list_filter = ("department",)
    search_fields = ("code", "title")


@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ("name", "location")
    search_fields = ("name", "location")


@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = (
        "course",
        "department",
        "level",
        "venue",
        "day",
        "start_time",
        "end_time",
    )
    list_filter = ("department", "level", "day", "venue")
    search_fields = (
        "course__code",
        "course__title",
        "venue__name",
        "venue__location",
    )