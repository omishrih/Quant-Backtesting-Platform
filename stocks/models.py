from django.db import models
from core.models import BaseModel


class Company(BaseModel):

    symbol = models.CharField(
        max_length=30,
        unique=True
    )

    company_name = models.CharField(
        max_length=255
    )

    sector = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    industry = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    market_cap = models.BigIntegerField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.symbol}"

class StockPrice(BaseModel):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="prices"
    )

    date = models.DateField()

    open_price = models.FloatField()

    high_price = models.FloatField()

    low_price = models.FloatField()

    close_price = models.FloatField()

    volume = models.BigIntegerField()

    class Meta:
        unique_together = (
            "company",
            "date"
        )

class FundamentalData(BaseModel):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="fundamentals"
    )

    report_date = models.DateField()

    market_cap = models.BigIntegerField(
        null=True,
        blank=True
    )

    roe = models.FloatField(
        null=True,
        blank=True
    )

    roce = models.FloatField(
        null=True,
        blank=True
    )

    pe_ratio = models.FloatField(
        null=True,
        blank=True
    )

    pat = models.FloatField(
        null=True,
        blank=True
    )

    revenue = models.BigIntegerField(
        null=True,
        blank=True
    )

    book_value = models.FloatField(
        null=True,
        blank=True
    )

    debt_to_equity = models.FloatField(
        null=True,
        blank=True
    )

    class Meta:
        unique_together = (
            "company",
            "report_date"
        )