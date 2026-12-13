from datetime import datetime

from fastapi import FastAPI, HTTPException, status, Depends

from app.schemas import (
    QuestionCreate,
    QuestionResponse,
    QuestionShort,
    QuestionFull,
    EvaluationResponse,
    AnswerCreate
)
from app.ai_client import evaluate_answer
from app.dependencies import get_ai_client, get_current_user

app = FastAPI(
    title="Interview Prep Bot",
    description="API для подготовки к собеседованиям",
    version="0.1.0",
)

# Имитация базы данных (пока без БД)
questions = [
    {
        "id": 1,
        "topic": "python",
        "text": "Что такое GIL?",
        "difficulty": 4,
        "answers": [],
        "created_at": f"{datetime.now()}",
    },
    {
        "id": 2,
        "topic": "python",
        "text": "Чем list отличается от tuple?",
        "difficulty": 3,
        "answers": [],
        "created_at": f"{datetime.now()}",
    },
    {
        "id": 3,
        "topic": "sql",
        "text": "Что такое индекс?",
        "difficulty": 2,
        "answers": [],
        "created_at": f"{datetime.now()}",
    },
    {
        "id": 4,
        "topic": "fastapi",
        "text": "Что такое Dependency Injection?",
        "difficulty": 4,
        "answers": [],
        "created_at": f"{datetime.now()}",
    },
]
answers = []


@app.get("/questions/{question_id}", response_model=QuestionFull)
async def get_question(question_id: int) -> dict:
    db = questions
    for q in db:
        if q["id"] == question_id:
            return q
    return {"error": "Question not found!"}


@app.get("/questions", response_model=list[QuestionShort])
async def get_questions(topic: str | None = None, limit: int = 10) -> list[dict]:
    db = questions
    if topic:
        db = [q for q in db if q["topic"] == topic]

    return db[:limit]


@app.get("/questions/{question_id}/answers")
async def get_answers(question_id: int, limit: int = 5) -> dict:
    return {"questions_id": question_id, "limit": limit, "answers": []}


@app.post("/questions", status_code=201, response_model=QuestionResponse)
async def create_question(
        question: QuestionCreate,
        current_user: dict = Depends(get_current_user),  # ← защита
):
    question_id = max(q["id"] for q in questions) + 1
    new_question = {
        "id": question_id, 
        "topic": question.topic, 
        "text": question.text, 
        "difficulty": question.difficulty, 
        "created_at": f"{datetime.now()}"
        }
    questions.append(new_question)
    return new_question


@app.delete("/questions/{question_id}", status_code=204)
async def delete_question(question_id: int):
    for q in questions:
        if q["id"] == question_id:
            questions.remove(q)
    return True


@app.post('/questions/{question_id}/evaluate', response_model=EvaluationResponse)
async def evaluate_user_answer(
    question_id: int, 
    answer: AnswerCreate,
    ai_client=Depends(get_ai_client)
):
    """
    Принимает ответ пользователя и передает его AI на оценку
    """
    question = next((q for q in questions if q['id'] == question_id), None)

    if not question:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Question not found")

    evaluation = await ai_client(question['text'], answer.text)

    new_id = len(answers) + 1
    answers.append({
        "id": new_id,
        "question_id": question_id,
        "text": answer.text,
        "created_at": datetime.now(),
        "evaluation": evaluation
    })

    return {'answer_id': new_id, 'evaluation': evaluation}


@app.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    """
    Защищённая ручка: возвращает текущего пользователя.
    """
    return current_user
