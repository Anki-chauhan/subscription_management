from django.utils import timezone

from .base import SubscriptionState
from rest_framework.exceptions import ValidationError

class PaidActiveState(SubscriptionState):
    """
    Paid subscription.
    """

    def upgrade(self, subscription, new_plan):
        subscription.plan = new_plan
        subscription.plan_snapshot = new_plan.to_snapshot()

        subscription.start_date = timezone.now().date()
        subscription.end_date = (
            subscription.start_date +
            timezone.timedelta(days=new_plan.duration_days)
        )

        subscription.save()

        return subscription

    def downgrade(self, subscription, new_plan):
        if new_plan.name.lower() == "trial":   # ya new_plan.plan_type == "TRIAL"
            raise ValidationError(
                "Cannot downgrade to Trial plan."
            )
        subscription.plan = new_plan
        subscription.plan_snapshot = new_plan.to_snapshot()

        subscription.save()

        return subscription

    def cancel(self, subscription):
        subscription.status = subscription.Status.CANCELLED
        subscription.cancelled_at = timezone.now()
        subscription.save()

        return subscription