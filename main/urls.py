from django.urls import path
from .views import (
    student_home_view, detail_student_view, 
    create_student_view, update_student_view,
    update_patch_student_view, delete_student_view,
    
    teachers_view, detail_teacher_view, create_teacher_view,
    update_teacher_view, patch_update_teacher_view,
    
    UniverAPIView, UniverDELETEUPDATEDETAILView
)


urlpatterns = [
    path("students/", student_home_view, name="students"),
    path("student/<int:pk>/", detail_student_view, name="detail-student"),
    path("student/create/", create_student_view, name="create-student"),
    path("student/update/<int:pk>/", update_student_view, name="update-student"),
    path("student/patch/<int:pk>/", update_patch_student_view, name="update-patch-student"),
    path("student/delete/<int:pk>/", delete_student_view, name="delete-student"),
    
    path("teachers/", teachers_view),
    path("teacher/<int:pk>/", detail_teacher_view, name="detail-teacher"),
    path("teacher/create/", create_teacher_view, name="create-teacher"),
    path("teacher/update/<int:pk>/", update_teacher_view, name="update-teacher"),
    path("teacher/patch/update/<int:id>/", patch_update_teacher_view, name="patch-update-teacher"),
    
    path("univers/", UniverAPIView.as_view(), name="all-univers"),
    path("univer/<int:pk>/", UniverDELETEUPDATEDETAILView.as_view(), name="univer-changes")
        
]
