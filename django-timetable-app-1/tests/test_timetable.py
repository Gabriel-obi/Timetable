from django.test import TestCase
from timetable.models import TimetableEntry

class TimetableModelTest(TestCase):

    def setUp(self):
        TimetableEntry.objects.create(
            course_code="CS101",
            course_title="Introduction to Computer Science",
            lecture_venue="Room 101",
            day="Monday",
            time="09:00"
        )
        TimetableEntry.objects.create(
            course_code="CS102",
            course_title="Data Structures",
            lecture_venue="Room 102",
            day="Tuesday",
            time="10:00"
        )

    def test_timetable_entry_creation(self):
        entry = TimetableEntry.objects.get(course_code="CS101")
        self.assertEqual(entry.course_title, "Introduction to Computer Science")
        self.assertEqual(entry.lecture_venue, "Room 101")
        self.assertEqual(entry.day, "Monday")
        self.assertEqual(entry.time, "09:00")

    def test_timetable_entry_count(self):
        entries = TimetableEntry.objects.all()
        self.assertEqual(entries.count(), 2)

    def test_timetable_entry_update(self):
        entry = TimetableEntry.objects.get(course_code="CS101")
        entry.course_title = "Intro to CS"
        entry.save()
        updated_entry = TimetableEntry.objects.get(course_code="CS101")
        self.assertEqual(updated_entry.course_title, "Intro to CS")

    def test_timetable_entry_deletion(self):
        entry = TimetableEntry.objects.get(course_code="CS101")
        entry.delete()
        with self.assertRaises(TimetableEntry.DoesNotExist):
            TimetableEntry.objects.get(course_code="CS101")

    def test_no_schedule_conflict(self):
        TimetableEntry.objects.create(
            course_code="CS103",
            course_title="Algorithms",
            lecture_venue="Room 101",
            day="Monday",
            time="09:00"
        )
        conflicting_entries = TimetableEntry.objects.filter(
            lecture_venue="Room 101",
            day="Monday",
            time="09:00"
        )
        self.assertEqual(conflicting_entries.count(), 1)  # Only the first entry should exist