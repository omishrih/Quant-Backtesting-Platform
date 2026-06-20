from rest_framework import serializers


class BacktestSerializer(
    serializers.Serializer
):

    start_date = serializers.DateField()

    end_date = serializers.DateField()

    portfolio_size = serializers.IntegerField(
        default=20
    )

    market_cap_min = serializers.FloatField(
        required=False
    )

    roce_min = serializers.FloatField(
        required=False
    )

    position_sizing = serializers.CharField(
        default="equal"
    )

    rebalancing_frequency = serializers.ChoiceField(
        choices=[
            "monthly",
            "quarterly",
            "yearly"
        ],
        default="yearly"
    )

    initial_capital = serializers.FloatField(
        default=100000
    )