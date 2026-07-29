from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from plans.models import Plan

from .models import Subscription
from .serializers import (
    SubscriptionSerializer,
    SubscriptionCreateSerializer,
    ChangePlanSerializer,
)
from .services import SubscriptionService
from rest_framework import generics

class SubscriptionListAPIView(generics.ListAPIView):
    queryset = (
        Subscription.objects
        .select_related("plan")
        .all()
        .order_by("-created_at")
    )

    serializer_class = SubscriptionSerializer


class SubscriptionDetailAPIView(generics.RetrieveAPIView):
    queryset = (
        Subscription.objects
        .select_related("plan")
        .all()
    )

    serializer_class = SubscriptionSerializer

class SubscriptionCreateAPIView(APIView):

    def post(self, request):

        serializer = SubscriptionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        plan = get_object_or_404(Plan,pk=serializer.validated_data["plan_id"])

        subscription = SubscriptionService.create_subscription(
            customer_id=serializer.validated_data["customer_id"],
            plan=plan,
        )

        return Response(
            SubscriptionSerializer(subscription).data,
            status=status.HTTP_201_CREATED,
        )


class SubscriptionUpgradeAPIView(APIView):

    def post(self, request, pk):

        serializer = ChangePlanSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        subscription = get_object_or_404(
            Subscription,
            pk=pk,
        )

        plan = get_object_or_404(
            Plan,
            pk=serializer.validated_data["plan_id"],
        )

        subscription = SubscriptionService.upgrade_subscription(
            subscription,
            plan,
        )

        return Response(
            SubscriptionSerializer(subscription).data
        )


class SubscriptionDowngradeAPIView(APIView):

    def post(self, request, pk):

        serializer = ChangePlanSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        subscription = get_object_or_404(
            Subscription,
            pk=pk,
        )

        plan = get_object_or_404(
            Plan,
            pk=serializer.validated_data["plan_id"],
        )

        subscription = SubscriptionService.downgrade_subscription(
            subscription,
            plan,
        )

        return Response(
            SubscriptionSerializer(subscription).data
        )


class SubscriptionCancelAPIView(APIView):

    def post(self, request, pk):

        subscription = get_object_or_404(
            Subscription,
            pk=pk,
        )

        subscription = SubscriptionService.cancel_subscription(
            subscription,
        )

        return Response(
            SubscriptionSerializer(subscription).data
        )