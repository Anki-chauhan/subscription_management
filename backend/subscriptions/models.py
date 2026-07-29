from django.db import models

# Create your models here.
import uuid

from django.db import models

from common.models import BaseModel
from plans.models import Plan


class Subscription(BaseModel):

    class Status(models.TextChoices):
        TRIAL_ACTIVE = "TRIAL_ACTIVE", "Trial Active"
        TRIAL_EXPIRED = "TRIAL_EXPIRED", "Trial Expired"
        PAID_ACTIVE = "PAID_ACTIVE", "Paid Active"
        CANCELLED = "CANCELLED", "Cancelled"

    customer_id = models.UUIDField(
        default=uuid.uuid4,
        db_index=True,
    )

    plan = models.ForeignKey(
        Plan,
        on_delete=models.PROTECT,
        related_name="subscriptions",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.TRIAL_ACTIVE,
    )

    start_date = models.DateField()

    end_date = models.DateField()

    cancelled_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    plan_snapshot = models.JSONField()

    class Meta:
        ordering = ("-created_at",)
        indexes = [
            models.Index(fields=["customer_id"]),
            models.Index(fields=["status"]),
            models.Index(fields=["end_date"]),
        ]

    def __str__(self):
        return f"{self.customer_id} - {self.plan.name}"