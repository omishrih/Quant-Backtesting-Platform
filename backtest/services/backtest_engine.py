import pandas as pd

from stocks.models import (
Company,
FundamentalData,
StockPrice
)

from datetime import datetime
import numpy as np

from backtest.metrics import (
calculate_sharpe,
calculate_max_drawdown
)

class BacktestEngine:

    def __init__(self, params):

        self.params = params

    def filter_stocks(self):

        qs = FundamentalData.objects.select_related(
            "company"
        )

        market_cap_min = self.params.get(
            "market_cap_min"
        )

        roce_min = self.params.get(
            "roce_min"
        )

        if market_cap_min:

            qs = qs.filter(
                market_cap__gte=market_cap_min
            )

        if roce_min:

            qs = qs.filter(
                roe__gte=(roce_min / 100)
            )

        qs = qs.filter(
            pat__gt=0
        )

        return qs

    def rank_stocks(self, stocks):

        ranking_rules = self.params.get(
            "ranking_rules",
            []
        )

        stocks = list(stocks)

        if not ranking_rules:
            return stocks

        for stock in stocks:

            stock.composite_rank = 0

        for rule in ranking_rules:

            metric = rule.get("metric")

            order = rule.get(
                "order",
                "desc"
            )

            reverse = order == "desc"

            ranked = sorted(
                stocks,
                key=lambda x: getattr(
                    x,
                    metric,
                    0
                ) or 0,
                reverse=reverse
            )

            for rank, stock in enumerate(
                ranked,
                start=1
            ):
                stock.composite_rank += rank

        stocks = sorted(
            stocks,
            key=lambda x: x.composite_rank
        )

        return stocks

    def select_portfolio(self, stocks):

        portfolio_size = self.params.get(
            "portfolio_size",
            20
        )

        return stocks[:portfolio_size]

    def calculate_weights(self, stocks):

        position_sizing = self.params.get(
            "position_sizing",
            "equal"
        )

        weights = {}

        if position_sizing == "equal":

            weight = 1 / len(stocks)

            for stock in stocks:

                weights[
                    stock.company.symbol
                ] = round(weight, 4)

        elif position_sizing == "market_cap":

            total_market_cap = sum(
                stock.market_cap or 0
                for stock in stocks
            )

            for stock in stocks:

                weights[
                    stock.company.symbol
                ] = round(
                    (stock.market_cap or 0)
                    / total_market_cap,
                    4
                )

        elif position_sizing == "roe":

            total_roe = sum(
                stock.roe or 0
                for stock in stocks
            )

            for stock in stocks:

                weights[
                    stock.company.symbol
                ] = round(
                    (stock.roe or 0)
                    / total_roe,
                    4
                )

        return weights

    def get_stock_return(self, symbol):

        start_date = self.params.get(
            "start_date"
        )

        end_date = self.params.get(
            "end_date"
        )

        company = Company.objects.get(
            symbol=symbol
        )

        prices = StockPrice.objects.filter(
            company=company,
            date__gte=start_date,
            date__lte=end_date
        ).order_by("date")

        if prices.count() < 2:
            return 0

        first_price = prices.first().close_price

        last_price = prices.last().close_price

        return (
            last_price - first_price
        ) / first_price

    def run(self):

        stocks = self.filter_stocks()

        ranked = self.rank_stocks(
            stocks
        )

        portfolio = self.select_portfolio(
            ranked
        )

        weights = self.calculate_weights(
            portfolio
        )

        portfolio_return = 0

        stock_returns = []

        for stock in portfolio:

            symbol = stock.company.symbol

            stock_return = self.get_stock_return(
                symbol
            )

            stock_returns.append(
                stock_return
            )

            portfolio_return += (
                weights[symbol]
                * stock_return
            )

        initial_capital = self.params.get(
            "initial_capital",
            100000
        )
        rebalancing_frequency = self.params.get(
            "rebalancing_frequency",
            "yearly"
        )

        final_capital = (
            initial_capital
            * (1 + portfolio_return)
        )

        sharpe_ratio = float(
            calculate_sharpe(
                stock_returns
            )
        )

        equity_curve = [
            initial_capital,
            final_capital
        ]

        max_drawdown = float(
            calculate_max_drawdown(
                equity_curve
            )
        )

        portfolio_logs = (
            self.generate_portfolio_logs(
                portfolio,
                weights
            )
        )


        return {

            "portfolio_return":
                round(
                    portfolio_return * 100,
                    2
                ),

            "initial_capital":
                initial_capital,

            "final_capital":
                round(
                    final_capital,
                    2
                ),

            "sharpe_ratio":
                sharpe_ratio,

            "max_drawdown":
                max_drawdown,

            "portfolio_logs":
                portfolio_logs,
                "rebalancing_frequency":
                    rebalancing_frequency
        }

    def generate_portfolio_logs(
        self,
        portfolio,
        weights
    ):

        logs = []

        for stock in portfolio:

            logs.append({

                "symbol":
                    stock.company.symbol,

                "weight":
                    round(
                        weights.get(
                            stock.company.symbol,
                            0
                        ) * 100,
                        2
                    ),

                "roe":
                    round(
                        (stock.roe or 0) * 100,
                        2
                    ),

                "pe_ratio":
                    round(
                        stock.pe_ratio or 0,
                        2
                    ),

                "market_cap":
                    stock.market_cap
            })

        return logs
