from django.contrib import admin
from .models import Student, Category, Achievement

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'register_number', 'course', 'batch', 'status')
    list_filter = ('status', 'department', 'batch')
    search_fields = ('name', 'register_number', 'email')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'category', 'status', 'date')
    list_filter = ('status', 'category', 'date')
    search_fields = ('title', 'student__name', 'student__register_number')
