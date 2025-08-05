from rest_framework import serializers

class APISerializer(serializers.Serializer):
    last_name = serializers.CharField(max_length=100, help_text="Фамилия")
    first_name = serializers.CharField(max_length=100, help_text="Имя")
    phone = serializers.RegexField(
        regex=r'^\+7\d{10}$',
        help_text="Телефон в формате +79999999999"
    )
    email = serializers.EmailField(required=False, help_text="Email (необязательно)")
    comment = serializers.CharField(required=False, allow_blank=True, help_text="Комментарий")
