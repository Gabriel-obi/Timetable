from django.contrib import admin
from .models import TimetableEntry

class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ('course_code', 'course_title', 'lecture_venue', 'day', 'time')
    search_fields = ('course_code', 'course_title')
    list_filter = ('day', 'lecture_venue')

admin.site.register(TimetableEntry, TimetableEntryAdmin)