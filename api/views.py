from rest_framework import generics
from .models import School, Teacher, Student
from .serializers import SchoolSerializer, TeacherSerializer, StudentSerializer
from django.shortcuts import render

def index(request):
    return render(request, "api/index.html")


class SchoolListView(generics.ListAPIView):
    queryset = School.objects.all().prefetch_related("students")  # optimized
    serializer_class = SchoolSerializer


class TeacherListView(generics.ListAPIView):
    queryset = Teacher.objects.all().prefetch_related("subjects")  # optimized
    serializer_class = TeacherSerializer


class StudentListView(generics.ListAPIView):
    queryset = Student.objects.select_related("school").all()  # optimized
    serializer_class = StudentSerializer
