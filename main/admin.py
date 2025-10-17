from django.contrib import admin
from .models import Course, Teacher, Contact


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'experience']
    search_fields = ['first_name', 'last_name']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'created_at']
    readonly_fields = ['created_at']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'level', 'price', 'students_count', 'is_active']
    list_filter = ['level', 'is_active']
    search_fields = ['title']
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('title', 'description', 'level', 'duration', 'price', 'image')
        }),
        ('Qo\'shimcha ma\'lumotlar', {
            'fields': ('students_count', 'lessons_count', 'language', 'requirements', 'is_active')
        }),
    )