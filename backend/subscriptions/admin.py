from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Subscription


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "customer_id",
        "plan",
        "status",
        "start_date",
        "end_date",
    )

    search_fields = (
        "customer_id",
    )

    list_filter = (
        "status",
        "plan",
    )