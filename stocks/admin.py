from django.contrib import admin
from .models import (
    Company,
    StockPrice,
    FundamentalData
)

admin.site.register(Company)
admin.site.register(StockPrice)
admin.site.register(FundamentalData)