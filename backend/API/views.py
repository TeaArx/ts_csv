from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import APISerializer
from drf_yasg.utils import swagger_auto_schema
import csv
from pathlib import Path

CSV_FILE = Path(__file__).resolve().parent.parent / "order.csv"

class APIView(APIView):
    @swagger_auto_schema(
        request_body=APISerializer,
        responses={201: "Заявка сохранена", 400: "Ошибка валидации"}
    )
    def post(self, request):
        """
        Принимает POST-заявку и сохраняет её в CSV-файл.
        """
        serializer = APISerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            write_header = not CSV_FILE.exists()
            with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data.keys())
                if write_header:
                    writer.writeheader()
                writer.writerow(data)
            return Response({"message": "Заявка сохранена"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
