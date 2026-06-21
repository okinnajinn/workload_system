from django.contrib import admin
from .models import Department, Position, AcademicDegree, AcademicTitle, Discipline, LessonType, StudyGroup, Teacher, Workload

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name']

@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']

@admin.register(AcademicDegree)
class AcademicDegreeAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(AcademicTitle)
class AcademicTitleAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Discipline)
class DisciplineAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name']

@admin.register(LessonType)
class LessonTypeAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(StudyGroup)
class StudyGroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
    search_fields = ['name']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['last_name', 'first_name', 'middle_name', 'position', 'department', 'rate']
    list_filter = ['department', 'position']
    search_fields = ['last_name', 'first_name']

@admin.register(Workload)
class WorkloadAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'discipline', 'lesson_type', 'study_group', 'hours', 'semester', 'academic_year']
    list_filter = ['academic_year', 'semester', 'teacher__department']
    search_fields = ['teacher__last_name', 'discipline__name']