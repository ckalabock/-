from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse

from models import CalculateRequest, Feedback, User, UserAge


api = FastAPI(title="Контрольная работа №1")

BASE_DIR = Path(__file__).resolve().parent
INDEX_FILE = BASE_DIR / "index.html"

welcome_message = {"message": "Авторелоад действительно работает"}
current_user = User(name="Кимов Павел", id=1)
feedbacks: list[Feedback] = []


@api.get("/welcome")
def get_welcome_message() -> dict[str, str]:
    return welcome_message


@api.get("/", response_model=None)
def get_root(request: Request):
    accept = request.headers.get("accept", "")
    if "text/html" in accept:
        return FileResponse(INDEX_FILE)
    return welcome_message


@api.post("/calculate")
def calculate_sum(payload: CalculateRequest) -> dict[str, float]:
    return {"result": payload.num1 + payload.num2}


@api.get("/users")
def get_user() -> User:
    return current_user


@api.post("/user")
def check_user_age(user: UserAge) -> dict[str, str | int | bool]:
    user_data = user.model_dump()
    user_data["is_adult"] = user.age >= 18
    return user_data


@api.post("/feedback")
def add_feedback(feedback: Feedback) -> dict[str, str]:
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}


@api.get("/feedbacks")
def list_feedbacks() -> list[Feedback]:
    return feedbacks
