from django.contrib import admin
from .models import Univer, Teacher, Student


@admin.register(Univer)
class UniverAdmin(admin.ModelAdmin):
    list_display = ["name", 'is_active']
    search_fields = ('name',)
    list_filter = ("name",)
    prepopulated_fields = {"slug":("name",)}


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ["fullname", 'gender', 'univer']
    search_fields = ('fullname',  'profession')
    list_filter = ("gender",'univer')
    ordering = ('fullname',)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["name", 'phone', 'gender', 'univer']
    search_fields = ('name','gender', 'course', 'phone')
    ordering = ('course','-is_active')
    list_filter = ("gender",'univer')

    