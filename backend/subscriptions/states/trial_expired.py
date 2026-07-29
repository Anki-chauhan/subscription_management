from .base import SubscriptionState


class TrialExpiredState(SubscriptionState):
    """
    Trial has expired.
    """

    def upgrade(self, subscription, new_plan):
        raise NotImplementedError

    def downgrade(self, subscription, new_plan):
        raise NotImplementedError

    def cancel(self, subscription):
        raise NotImplementedError