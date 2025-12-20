from typing import List, Optional
from beanie import Document
from pydantic import BaseModel
from datetime import datetime

class Question(BaseModel):
    title: str
    options: List[str]
    correct_answer: str # The string value of the correct option

class Quiz(Document):
    title: str
    questions: List[Question]
    created_at: datetime = datetime.now()

    class Settings:
        name = "quizzes"

class SubmitRequest(BaseModel):
    answers: dict # { "question_index": "selected_option" }