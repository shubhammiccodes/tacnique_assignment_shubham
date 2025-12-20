from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from typing import List
import os
from dotenv import load_dotenv
from contextlib import asynccontextmanager

from server.models import Quiz, SubmitRequest

load_dotenv()

# Lifespan event to handle DB connection on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncIOMotorClient(os.getenv("MONGO_URI"))
    await init_beanie(database=client.quiz_db, document_models=[Quiz])
    yield

app = FastAPI(lifespan=lifespan)

# CORS Setup (Allow Frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"status": "ok"}

@app.post("/api/quizzes", response_model=Quiz)
async def create_quiz(quiz: Quiz):
    await quiz.insert()
    return quiz

@app.get("/api/quizzes/{id}", response_model=Quiz)
async def get_quiz(id: str):
    quiz = await Quiz.get(id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz

@app.post("/api/quizzes/{id}/solve")
async def solve_quiz(id: str, submission: SubmitRequest):
    quiz = await Quiz.get(id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    score = 0
    total = len(quiz.questions)

    # Calculate Score
    for index_str, selected_option in submission.answers.items():
        idx = int(index_str)
        if 0 <= idx < total:
            if quiz.questions[idx].correct_answer == selected_option:
                score += 1

    return {"score": score, "total": total}