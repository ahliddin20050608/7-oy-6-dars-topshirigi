from django.shortcuts import render, get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from .models import Student, Teacher, Univer
from .serializers import StudentSerializer, TeacherSerializer, UniverSerializer

@api_view(["GET"])
def student_home_view(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def detail_student_view(request, pk):
    student = get_object_or_404(Student, pk=pk)
    serializer = StudentSerializer(student)
    return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(["POST"])
def create_student_view(request):
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def update_student_view(request, pk):
    students = get_object_or_404(Student, pk=pk)
    serializer = StudentSerializer(students, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PATCH"])
def update_patch_student_view(request, pk):
    students = get_object_or_404(Student, pk=pk)
    serializer = StudentSerializer(students, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
def delete_student_view(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return Response({"message":"Student o'chirildi!"})


@api_view()
def teachers_view(request):
    teachers = Teacher.objects.all()
    ser = TeacherSerializer(teachers, many=True)
    return Response(ser.data)


@api_view(['GET'])
def detail_teacher_view(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    ser = TeacherSerializer(teacher)
    return Response(ser.data)


@api_view(['POST'])
def create_teacher_view(request):
    serializer = TeacherSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_teacher_view(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    serializer = TeacherSerializer(teacher, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def patch_update_teacher_view(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    serializer = TeacherSerializer(teacher, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_teacher_view(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    teacher.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


class UniverAPIView(APIView):
    def get(self, request):
        univer = Univer.objects.all()
        serializer = UniverSerializer(univer, many=True)
        return Response(serializer.data)
    def post(self, request):
        serializer = UniverSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    
class UniverDELETEUPDATEDETAILView(APIView):
    def get_object(self,pk):
        return get_object_or_404(Univer, pk=pk)     
    def put(self, request, pk):
        univer = self.get_object(pk=pk)
        serializer = UniverSerializer(univer, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    def patch(self, request, pk):
        univer = self.get_object(pk=pk)
        serializer = UniverSerializer(univer, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    def delete(self, request, pk):
        univer = self.get_object(pk=pk)
        univer.delete()
        return Response({"message":"Univer deleted!"})