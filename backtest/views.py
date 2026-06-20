from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import (
    BacktestSerializer
)

from .services.backtest_engine import (
    BacktestEngine
)

from .metrics import (
    calculate_cagr
)

class RunBacktestAPIView(
    APIView
):

    def post(
        self,
        request
    ):

        serializer = (
            BacktestSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        params = (
            serializer.validated_data
        )

        params["ranking_rules"] = [

            {
                "metric": "roe",
                "order": "desc"
            },

            {
                "metric": "pe_ratio",
                "order": "asc"
            }
        ]

        result = (
            BacktestEngine(
                params
            ).run()
        )

        years = (
            params["end_date"].year
            -
            params["start_date"].year
        )

        cagr = calculate_cagr(
            result["initial_capital"],
            result["final_capital"],
            years
        )

        result["cagr"] = round(
            cagr,
            2
        )

        return Response(
            result,
            status=status.HTTP_200_OK
        )