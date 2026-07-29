from django.db import models

from common.models import BaseModel


class Plan(BaseModel):

    class Tier(models.IntegerChoices):
        TRIAL = 0, "Trial"
        BASIC = 1, "Basic"
        PRO = 2, "Pro"
        ENTERPRISE = 3, "Enterprise"

    name = models.CharField(
        max_length=50,
        unique=True,
    )

    tier = models.PositiveSmallIntegerField(
        choices=Tier.choices,
        unique=True,
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    duration_days = models.PositiveIntegerField()

    max_projects = models.PositiveIntegerField()

    api_limit = models.PositiveIntegerField()

    team_members = models.PositiveIntegerField()

    has_sso = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["tier"]

    def __str__(self):
        return self.name
    
    def to_snapshot(self):
        return {
            "id": self.id,
            "name": self.name,
            "tier": self.tier,
            "price": str(self.price),
            "duration_days": self.duration_days,
            "max_projects": self.max_projects,
            "api_limit": self.api_limit,
            "team_members": self.team_members,
            "has_sso": self.has_sso,
            "is_active": self.is_active,
        }