from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Timetable(models.Model):
    course_code = models.CharField(max_length=10)
    course_title = models.CharField(max_length=200)
    lecture_venue = models.CharField(max_length=100)
    day_of_week = models.CharField(max_length=9)  # e.g., 'Monday', 'Tuesday', etc.
    start_time = models.TimeField()
    end_time = models.TimeField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('lecture_venue', 'day_of_week', 'start_time', 'end_time')

    def __str__(self):
        return f"{self.course_code} - {self.course_title} ({self.day_of_week})"