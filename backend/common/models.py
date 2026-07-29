from django.db import models
from django.utils import timezone


class BaseModel(models.Model):

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    # deleted_at = models.DateTimeField(
    #     null=True,
    #     blank=True
    # )

    # objects = ActiveManager()

    # all_objects = models.Manager()

    class Meta:
        abstract = True

    # def soft_delete(self):
    #     self.deleted_at = timezone.now()
    #     self.save(update_fields=["deleted_at"])

    # def restore(self):
    #     self.deleted_at = None
    #     self.save(update_fields=["deleted_at"])

    # def hard_delete(self):
    #     super().delete()

    # def delete(self, using=None, keep_parents=False):
    #     self.soft_delete()