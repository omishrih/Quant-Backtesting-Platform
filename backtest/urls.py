from django.urls import path

from .views import (
    RunBacktestAPIView
)

urlpatterns = [

    path(
        "run/",
        RunBacktestAPIView.as_view()
    )

]