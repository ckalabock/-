# Контрольная работа №1 (FastAPI)

Покрыты задания 1.1-2.2*.

## Запуск в VS Code

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn app:api --reload
```

- Сервер: `http://127.0.0.1:8000`
- Swagger: `http://127.0.0.1:8000/docs`

## Маршруты

- `GET /`: если запрос из браузера (`Accept: text/html`) - отдаёт `index.html`; иначе возвращает JSON приветствия.
- `GET /welcome`: JSON приветствия (дублирующий маршрут для проверки 1.1).
- `POST /calculate`: сумма двух чисел.
- `GET /users`: данные пользователя.
- `POST /user`: возвращает пользователя с полем `is_adult`.
- `POST /feedback`: валидация и сохранение отзыва.
- `GET /feedbacks`: список сохранённых отзывов.

## Пример payload для /feedback

```json
{
  "name": "Артур",
  "message": "Это тяжело, но я справлюсь!"
}
```

## GitHub

```powershell
git add .
git commit -m "Complete FastAPI control work #1"
git push
```
