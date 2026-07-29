from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from .exceptions import (
    InvalidDowngradeException,
    InvalidUpgradeException,
    SubscriptionAlreadyExistsException,
    SubscriptionCancelledException,
)
from .factory import SubscriptionStateFactory
from .models import Subscription


class SubscriptionService:
    """
    Contains all subscription business logic.
    """

    @staticmethod
    @transaction.atomic
    def create_subscription(customer_id, plan):

        existing = Subscription.objects.filter(
            customer_id=customer_id,
            status__in=[
                Subscription.Status.TRIAL_ACTIVE,
                Subscription.Status.PAID_ACTIVE,
            ],
        ).exists()

        if existing:
            raise SubscriptionAlreadyExistsException()

        today = timezone.now().date()

        status = (
            Subscription.Status.TRIAL_ACTIVE
            if plan.tier == plan.Tier.TRIAL
            else Subscription.Status.PAID_ACTIVE
        )

        return Subscription.objects.create(
            customer_id=customer_id,
            plan=plan,
            status=status,
            start_date=today,
            end_date=today + timedelta(days=plan.duration_days),
            plan_snapshot=plan.to_snapshot(),
        )

    @staticmethod
    @transaction.atomic
    def upgrade_subscription(subscription, new_plan):

        if subscription.status == Subscription.Status.CANCELLED:
            raise SubscriptionCancelledException()

        if new_plan.tier <= subscription.plan.tier:
            raise InvalidUpgradeException()

        state = SubscriptionStateFactory.get_state(subscription)

        return state.upgrade(subscription, new_plan)

    @staticmethod
    @transaction.atomic
    def downgrade_subscription(subscription, new_plan):

        if subscription.status == Subscription.Status.CANCELLED:
            raise SubscriptionCancelledException()

        if new_plan.tier >= subscription.plan.tier:
            raise InvalidDowngradeException()

        state = SubscriptionStateFactory.get_state(subscription)

        return state.downgrade(subscription, new_plan)

    @staticmethod
    @transaction.atomic
    def cancel_subscription(subscription):

        if subscription.status == Subscription.Status.CANCELLED:
            raise SubscriptionCancelledException()

        state = SubscriptionStateFactory.get_state(subscription)

        return state.cancel(subscription)