from django.shortcuts import render

# Create your views here.
from rest_framework import generics

from .models import Plan
from .serializers import PlanSerializer


class PlanListCreateView(generics.ListCreateAPIView):
    queryset = Plan.objects.all().order_by("tier")
    serializer_class = PlanSerializer


class PlanDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Plan.objects.all()
    serializer_class = PlanSerializer