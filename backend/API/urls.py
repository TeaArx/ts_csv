from django.urls import path
from .views import APIView

urlpatterns = [
    path("submit/", APIView.as_view(), name="order-submit"),
]
