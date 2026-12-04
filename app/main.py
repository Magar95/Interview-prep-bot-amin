from fastapi import FastAPI
from pydantic import BaseModel


class QuestionCreate(BaseModel):
    topic: str
    text: str
    

app = FastAPI(
    title="Interview Prep Bot",
    description="API для подготовки к собеседованиям",
    version="0.1.0",
)

# Имитация базы данных (пока без БД)
questions = [
    {"id": 1, "topic": "python", "text": "Что такое GIL?"},
    {"id": 2, "topic": "python", "text": "Чем list отличается от tuple?"},
    {"id": 3, "topic": "sql", "text": "Что такое индекс?"},
    {"id": 4, "topic": "fastapi", "text": "Что такое Dependency Injection?"},
]


@app.get("/questions/{question_id}")
def get_question(question_id: int) -> dict:
    db = questions
    for q in db:
        if q["id"] == question_id:
            return q
    return {"error": "Question not found!"}


@app.get("/questions")
def get_questions(topic: str | None = None, limit: int = 10) -> list[dict]:
    db = questions
    if topic:
        db = [q for q in db if q["topic"] == topic]

    return db[:limit]


@app.get("/questions/{question_id}/answers")
def get_answers(question_id: int, limit: int = 5) -> dict:
    return {"questions_id": question_id, "limit": limit, "answers": []}


@app.post("/questions", status_code=201)
def create_question(question: QuestionCreate):
    question_id = max(q['id'] for q in questions) + 1
    new_question = {
        'id': question_id,
        'topic': question.topic,
        'text': question.text
    }
    questions.append(new_question)
    return new_question
