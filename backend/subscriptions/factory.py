from .models import Subscription

from .states.cancelled import CancelledState
from .states.paid_active import PaidActiveState
from .states.trial_active import TrialActiveState
from .states.trial_expired import TrialExpiredState


class SubscriptionStateFactory:

    @staticmethod
    def get_state(subscription):

        state_mapping = {
            Subscription.Status.TRIAL_ACTIVE: TrialActiveState,
            Subscription.Status.TRIAL_EXPIRED: TrialExpiredState,
            Subscription.Status.PAID_ACTIVE: PaidActiveState,
            Subscription.Status.CANCELLED: CancelledState,
        }

        state_class = state_mapping.get(subscription.status)

        if not state_class:
            raise ValueError(
                f"Invalid subscription state: {subscription.status}"
            )

        return state_class()