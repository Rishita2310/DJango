from rest_framework import serializers
from .models import Student, Faculty

class FacultySerializer(serializers.ModelSerializer):
    class Meta:
        model = Faculty
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    stud=FacultySerializer(many=True, read_only=True)
    class Meta:
        model = Student
        fields = '__all__'