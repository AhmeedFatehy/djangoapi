from rest_framework import serializers
from .models import Course, Enrollment, Student, Teacher

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

    def validate(self, data):
        if data['student'].level < data['course'].level:
            raise serializers.ValidationError('Student level must be equal to or greater than course level.')
        if data['course'].teacher is None:
            raise serializers.ValidationError('Course must have a teacher before enrollment.')
        return data

class EnrollmentDetailSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'course', 'grade']

class StudentSerializer(serializers.ModelSerializer):
    enrollments = EnrollmentDetailSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'phone', 'image', 'age', 'gender', 'address', 'level', 'enrollments']