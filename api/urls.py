from django.urls import path
from .views import SchoolListView, TeacherListView, StudentListView, index

urlpatterns = [
    path("", index, name="index"),
    path("schools/", SchoolListView.as_view(), name="school-list"),
    path("teachers/", TeacherListView.as_view(), name="teacher-list"),
    path("students/", StudentListView.as_view(), name="student-list"),
]
