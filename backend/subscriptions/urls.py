from django.urls import path

from .views import (
    SubscriptionListAPIView,
    SubscriptionDetailAPIView,
    SubscriptionCreateAPIView,
    SubscriptionUpgradeAPIView,
    SubscriptionDowngradeAPIView,
    SubscriptionCancelAPIView,
)

urlpatterns = [
    path(
        "",
        SubscriptionListAPIView.as_view(),
        name="subscription-list",
    ),

    path(
        "create/",
        SubscriptionCreateAPIView.as_view(),
        name="subscription-create",
    ),

    path(
        "<int:pk>/",
        SubscriptionDetailAPIView.as_view(),
        name="subscription-detail",
    ),

    path(
        "<int:pk>/upgrade/",
        SubscriptionUpgradeAPIView.as_view(),
        name="subscription-upgrade",
    ),

    path(
        "<int:pk>/downgrade/",
        SubscriptionDowngradeAPIView.as_view(),
        name="subscription-downgrade",
    ),

    path(
        "<int:pk>/cancel/",
        SubscriptionCancelAPIView.as_view(),
        name="subscription-cancel",
    ),
]