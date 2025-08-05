# Веб-форма

Простое приложение, реализованной на Vue 3, и бэкенде Django.

---

## Стек 

### Backend (Django + DRF)
- Django
- Django REST Framework
- drf_yasg (Swagger документация)
- CSV-файл для хранения данных

### Frontend (Vue 3 + Vite + Tailwind CSS)
- Vue 3
- Vite
- Tailwind CSS
- vee-validate
- Axios

---

## Запуск проекта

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

---

### Frontend

1. Установите зависимости:
   ```bash
   npm install
   ```

2. Запустите Vite-сервер:
   ```bash
   npm run dev
   ```

3. Форма доступна по адресу:
   ```
   http://localhost:5173/
   ```

