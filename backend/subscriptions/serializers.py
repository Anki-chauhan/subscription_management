from rest_framework import serializers

from .models import Subscription


class SubscriptionSerializer(serializers.ModelSerializer):

    plan_name = serializers.CharField(
        source="plan.name",
        read_only=True
    )

    class Meta:
        model = Subscription
        fields = (
            "id",
            "customer_id",
            "plan",
            "plan_name",
            "status",
            "start_date",
            "end_date",
            "cancelled_at",
            "plan_snapshot",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class SubscriptionCreateSerializer(serializers.Serializer):
    customer_id = serializers.UUIDField()
    plan_id = serializers.IntegerField()


class ChangePlanSerializer(serializers.Serializer):
    plan_id = serializers.IntegerField()