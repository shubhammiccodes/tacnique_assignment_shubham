from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware 
from models import Quiz, Question, SubmitRequest
from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List
from dotenv import load_dotenv
from contextlib import asynccontextmanager
import os

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncIOMotorClient(os.getenv("MONGODB_URI"))
    await init_beanie(client[os.getenv("MONGODB_DB")], document_models=[Quiz])
    yield
    
app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.get("/")
async def root():
    return {"message": "Welcome to Quiz Management System"} 

@app.post("/api/quizzes", response_model=Quiz)
async def create_quiz(quiz: Quiz):
    await quiz.insert()
    return quiz

@app.post("/api/quizzes/{id}", response_model=Quiz)
async def get_quiz(id: str):
    quiz = await Quiz.get(id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    return quiz 
    
@app.post("/api/quizzes/{id}/solve")
async def solve_quiz(id: str, submit_request: SubmitRequest):
    quiz = await Quiz.get(id)
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    score = 0
    total = len(quiz.questions)


    for index_str, selected_option in submit_request.answers.items():
        index = int(index_str)
        if index < total and selected_option == quiz.questions[index].answer:
            score += 1
    
    return {"score": score, "total": total}           
    
   
  
