from fastapi import FastAPI

from app.schemas import QuestionCreate, QuestionResponse
    

app = FastAPI(
    title="Interview Prep Bot",
    description="API для подготовки к собеседованиям",
    version="0.1.0",
)

# Имитация базы данных (пока без БД)
questions = [
    {"id": 1, "topic": "python", "text": "Что такое GIL?", "difficulty": 4},
    {"id": 2, "topic": "python", "text": "Чем list отличается от tuple?", "difficulty": 3},
    {"id": 3, "topic": "sql", "text": "Что такое индекс?", "difficulty": 2},
    {"id": 4, "topic": "fastapi", "text": "Что такое Dependency Injection?", "difficulty": 4},
]


@app.get("/questions/{question_id}", response_model=QuestionResponse)
def get_question(question_id: int) -> dict:
    db = questions
    for q in db:
        if q["id"] == question_id:
            return q | {'name': 'Amin'}
    return {"error": "Question not found!"}


@app.get("/questions", response_model=list[QuestionResponse])
def get_questions(topic: str | None = None, limit: int = 10) -> list[dict]:
    db = questions
    if topic:
        db = [q for q in db if q["topic"] == topic]

    return db[:limit]


@app.get("/questions/{question_id}/answers")
def get_answers(question_id: int, limit: int = 5) -> dict:
    return {"questions_id": question_id, "limit": limit, "answers": []}


@app.post("/questions", status_code=201, response_model=QuestionResponse)
def create_question(question: QuestionCreate):
    question_id = max(q['id'] for q in questions) + 1
    new_question = {
        'id': question_id,
        'topic': question.topic,
        'text': question.text
    }
    questions.append(new_question)
    return new_question
