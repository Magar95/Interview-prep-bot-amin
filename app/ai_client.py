import asyncio


async def evaluate_answer(question, user_answer):
    """
    Отправляет текст вопроса с ответом пользователя в LLM для оценки.

    Args:
        question: Текст вопроса
        user_answer: Текст ответа пользователя

    Returns:
        dict: Оценка, фидбек, сильные, слабые стороны
    """
    await asyncio.sleep(0.5)

    return {
        "score": 7,
        "feedback": f"Оценка на вопрос {question[:30]} принят. Оценка 7",
        "strengths": ['...', '...'],
        "improvements": ['...', '...']
    }
