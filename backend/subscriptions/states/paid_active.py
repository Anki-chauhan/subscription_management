from django.utils import timezone

from .base import SubscriptionState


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
        subscription.plan = new_plan
        subscription.plan_snapshot = new_plan.to_snapshot()

        subscription.save()

        return subscription

    def cancel(self, subscription):
        subscription.status = subscription.Status.CANCELLED
        subscription.cancelled_at = timezone.now()
        subscription.save()

        return subscription