
from django.contrib import admin

from .models import School, SchoolDocument


class SchoolDocumentInline(admin.TabularInline):
    model = SchoolDocument
    extra = 1


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "address",
        "student_count",
        "email",
        "created_at",
    )

    search_fields = ("name", "address", "email")

    list_filter = ("created_at",)

    ordering = ("name",)

    inlines = [SchoolDocumentInline]


@admin.register(SchoolDocument)
class SchoolDocumentAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "school",
        "file",
        "uploaded_at",
    )

    search_fields = ("title", "school__name")

    list_filter = ("uploaded_at",)
