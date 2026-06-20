import numpy as np


def calculate_cagr(
    initial_capital,
    final_capital,
    years
):

    if (
        initial_capital <= 0
        or final_capital <= 0
        or years <= 0
    ):
        return 0

    cagr = (
        (
            final_capital
            /
            initial_capital
        ) ** (
            1 / years
        )
        - 1
    ) * 100

    return round(
        float(cagr),
        2
    )


def calculate_max_drawdown(
    equity_curve
):

    if not equity_curve:
        return 0

    peak = equity_curve[0]

    max_dd = 0

    for value in equity_curve:

        peak = max(
            peak,
            value
        )

        dd = (
            (
                peak
                -
                value
            )
            /
            peak
        ) * 100

        max_dd = max(
            max_dd,
            dd
        )

    return round(
        float(max_dd),
        2
    )


def calculate_sharpe(
    returns
):

    if not returns:
        return 0

    returns = np.array(
        returns,
        dtype=float
    )

    if len(returns) < 2:
        return 0

    std = np.std(
        returns
    )

    if (
        std == 0
        or np.isnan(std)
    ):
        return 0

    sharpe = (
        np.mean(
            returns
        )
        /
        std
    )

    if (
        np.isnan(sharpe)
        or np.isinf(sharpe)
    ):
        return 0

    return round(
        float(sharpe),
        2
    )