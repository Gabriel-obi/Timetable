from django.urls import path

from . import views

urlpatterns = [
    path("", views.timetable_list, name="timetable_list"),
    path("new/", views.timetable_create, name="timetable_create"),
    path("<int:pk>/edit/", views.timetable_edit, name="timetable_edit"),
    path("<int:pk>/delete/", views.timetable_delete, name="timetable_delete"),
]