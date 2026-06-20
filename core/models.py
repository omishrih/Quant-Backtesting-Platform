# core/models.py

from django.db import models

class BaseModel(models.Model):

    createdby = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    updatedby = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    createdon = models.DateTimeField(
        auto_now_add=True
    )

    updatedon = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        abstract = True