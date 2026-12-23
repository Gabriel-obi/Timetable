from django.core.exceptions import ValidationError
from django.test import TestCase

from timetable.models import Course, Department, TimetableEntry, Venue


class TimetableEntryTest(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name="Computer Science")
        self.course = Course.objects.create(code="CSC101", title="Introduction to Computing", department=self.department)
        self.venue = Venue.objects.create(name="LT 1", location="Main building")
        self.entry = TimetableEntry.objects.create(
            course=self.course,
            department=self.department,
            level="100",
            venue=self.venue,
            day="Monday",
            start_time="09:00",
            end_time="11:00",
        )

    def test_entry_creation(self):
        self.assertEqual(TimetableEntry.objects.count(), 1)
        self.assertEqual(str(self.entry), "CSC101 - Introduction to Computing (Monday)")

    def test_course_and_venue_crud_records(self):
        course = Course.objects.create(code="CSC102", title="Programming", department=self.department)
        venue = Venue.objects.create(name="LT 2")
        course.title = "Programming Fundamentals"
        course.save()
        venue.location = "Science block"
        venue.save()
        self.assertEqual(Course.objects.get(pk=course.pk).title, "Programming Fundamentals")
        self.assertEqual(Venue.objects.get(pk=venue.pk).location, "Science block")
        venue.delete()
        course.delete()

    def test_overlap_is_rejected(self):
        conflict = TimetableEntry(
            course=self.course,
            department=self.department,
            level="100",
            venue=self.venue,
            day="Monday",
            start_time="10:00",
            end_time="12:00",
        )
        with self.assertRaises(ValidationError):
            conflict.full_clean()

    def test_adjacent_slot_is_allowed(self):
        adjacent = TimetableEntry(
            course=self.course,
            department=self.department,
            level="100",
            venue=self.venue,
            day="Monday",
            start_time="11:00",
            end_time="12:00",
        )
        adjacent.full_clean()
        adjacent.save()
        self.assertEqual(TimetableEntry.objects.count(), 2)

    def test_list_filter_by_department_and_level(self):
        response = self.client.get("/", {"department": self.department.pk, "level": "100"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CSC101")