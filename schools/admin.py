from django.contrib import admin
from .models import School


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ("name", "address", "student_count", "email")
    search_fields = ("name", "address")
    list_filter = ("created_at",)