from beanie import Document
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class Question(BaseModel):
    question: str
    options: List[str]
    answer: str

class Quiz(Document):
    title: str
    questions: List[Question]
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    class Settings:
        name = "quizzes"    

class SubmitRequest(BaseModel):
    answers: dict
    