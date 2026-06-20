from django.core.management.base import BaseCommand
from stocks.nse100 import NSE_STOCKS

import yfinance as yf

from stocks.models import (
    Company,
    StockPrice,
    FundamentalData
)

from datetime import date


class Command(BaseCommand):

    help = "Fetch Stock Data"

    def handle(self, *args, **kwargs):

        for symbol in NSE_STOCKS:

            try:

                self.stdout.write(
                    self.style.SUCCESS(
                        f"Processing {symbol}"
                    )
                )

                ticker = yf.Ticker(symbol)

                info = ticker.info
                if not info:
                    continue

                company, created = Company.objects.update_or_create(

                    symbol=symbol,

                    defaults={

                        "company_name":
                            info.get(
                                "longName",
                                symbol
                            ),

                        "sector":
                            info.get("sector"),

                        "industry":
                            info.get("industry"),

                        "market_cap":
                            info.get("marketCap"),

                        "createdby":
                            "system",

                        "updatedby":
                            "system"
                    }
                )

                FundamentalData.objects.update_or_create(

                    company=company,

                    report_date=date.today(),

                    defaults={

                        "market_cap":
                            info.get("marketCap"),

                        "roe":
                            info.get(
                                "returnOnEquity"
                            ),

                        "pe_ratio":
                            info.get(
                                "trailingPE"
                            ),

                        "pat":
                            info.get(
                                "netIncomeToCommon"
                            ),

                        "revenue":
                            info.get(
                                "totalRevenue"
                            ),

                        "book_value":
                            info.get(
                                "bookValue"
                            ),

                        "debt_to_equity":
                            info.get(
                                "debtToEquity"
                            ),

                        "createdby":
                            "system",

                        "updatedby":
                            "system"
                    }
                )

                history = ticker.history(
                    period="5y"
                )

                for index, row in history.iterrows():

                    StockPrice.objects.update_or_create(

                        company=company,

                        date=index.date(),

                        defaults={

                            "open_price":
                                row["Open"],

                            "high_price":
                                row["High"],

                            "low_price":
                                row["Low"],

                            "close_price":
                                row["Close"],

                            "volume":
                                int(row["Volume"]),

                            "createdby":
                                "system",

                            "updatedby":
                                "system"
                        }
                    )

                self.stdout.write(
                    self.style.SUCCESS(
                        f"{symbol} completed"
                    )
                )

            except Exception as e:

                self.stdout.write(
                    self.style.ERROR(
                        str(e)
                    )
                )