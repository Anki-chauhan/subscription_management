from .base import SubscriptionState


class CancelledState(SubscriptionState):
    """
    Subscription is cancelled.
    """

    def upgrade(self, subscription, new_plan):
        raise NotImplementedError(
            "Cancelled subscription cannot be upgraded."
        )

    def downgrade(self, subscription, new_plan):
        raise NotImplementedError(
            "Cancelled subscription cannot be downgraded."
        )

    def cancel(self, subscription):
        raise NotImplementedError(
            "Subscription is already cancelled."
        )