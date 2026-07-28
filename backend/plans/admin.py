from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Plan


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "tier",
        "price",
        "duration_days",
        "is_active",
    )

    list_filter = (
        "tier",
        "is_active",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "tier",
    )