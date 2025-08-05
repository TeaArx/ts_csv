### Backend

1. Установите зависимости:
   ```bash
   poetry install
   ```

2. Запустите сервер разработки:
   ```bash
   poetry run python manage.py runserver
   ```

3. Эндпоинт для отправки заявок:
   ```
   POST /order/submit/
   ```

4. Swagger-документация доступна по адресу:
   ```
   http://localhost:8000/swagger/
   ```

Заявки сохраняются в файл `order.csv` в корне проекта.
