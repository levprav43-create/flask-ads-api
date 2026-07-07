# Flask REST API - Сайт объявлений

REST API для сайта объявлений на Flask.

## Поля объявления

- **id** - уникальный идентификатор
- **title** - заголовок (обязательное)
- **description** - описание
- **owner** - владелец (обязательное)
- **created_at** - дата создания

## Установка

    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt

## Запуск

    python app.py

Приложение запустится на http://localhost:5000

## API Эндпоинты

### GET /ads - получить все объявления

    GET http://localhost:5000/ads

### GET /ads?id=1 - получить объявление по ID

    GET http://localhost:5000/ads?id=1

### POST /ads - создать объявление

    POST http://localhost:5000/ads
    Content-Type: application/json

    {
      "title": "Продам ноутбук",
      "description": "Lenovo E14 G6",
      "owner": "Лев"
    }

### PUT /ads/1 - обновить объявление

    PUT http://localhost:5000/ads/1
    Content-Type: application/json

    {
      "title": "Новый заголовок"
    }

### DELETE /ads/1 - удалить объявление

    DELETE http://localhost:5000/ads/1

## Тестирование

Используйте файл test.http с расширением REST Client для VS Code.

