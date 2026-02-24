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
Вот готовые тестовые данные по каждому маршруту:

GET /
Тело не нужно.
Для JSON:
Заголовок Accept: application/json
Ожидаемо: {"message":"Авторелоад действительно работает"}
Для HTML:
Заголовок Accept: text/html
Ожидаемо: страница index.html
GET /welcome
Тело не нужно.
Ожидаемо:
{"message":"Авторелоад действительно работает"}
POST /calculate
Тесты:
{"num1": 5, "num2": 10}
{"num1": -3, "num2": 7}
{"num1": 2.5, "num2": 3.1}
GET /users
Тело не нужно.
Ожидаемо (пример):
{"name":"Ваше Имя и Фамилия","id":1}
POST /user
Тесты:
{"name":"Иван Иванов","age":17}
{"name":"Мария Петрова","age":18}
{"name":"Alex","age":25}
POST /feedback
Валидный:
{"name":"Артур","message":"Это тяжело, но я справлюсь!"}
Невалидный (короткое имя):

{"name":"А","message":"Это тяжело, но я справлюсь!"}
Невалидный (запрещенное слово):

{"name":"Артур","message":"Какой-то кринж у вас тут происходит..."}
GET /feedbacks
Тело не нужно.
Ожидаемо: список сохраненных отзывов (после POST /feedback).