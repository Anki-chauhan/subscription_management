from common.exceptions import (
    BusinessException,
    ConflictException,
)


class SubscriptionAlreadyExistsException(ConflictException):
    default_detail = "Customer already has an active subscription."


class InvalidUpgradeException(BusinessException):
    default_detail = "Upgrade is not allowed."


class InvalidDowngradeException(BusinessException):
    default_detail = "Downgrade is not allowed."


class SubscriptionCancelledException(BusinessException):
    default_detail = "Subscription is already cancelled."