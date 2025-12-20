from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from typing import List
import os
from dotenv import load_dotenv
from contextlib import asynccontextmanager

from server.models import Quiz, SubmitRequest

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

# Lifespan event to handle DB connection on startup
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.info("Lifespan started. Attempting to connect to MongoDB...")
    try:
        mongo_uri = os.getenv("MONGO_URI")
        if not mongo_uri:
            # Try to construct from components
            user = os.getenv("MONGO_USER")
            password = os.getenv("MONGO_PASS")
            host = os.getenv("MONGO_HOST")
            
            if user and password and host:
                from urllib.parse import quote_plus
                # valid for Atlas (srv) or standard if host includes port
                protocol = "mongodb+srv" if "mongodb.net" in host else "mongodb"
                mongo_uri = f"{protocol}://{quote_plus(user)}:{quote_plus(password)}@{host}"
                logging.info(f"Constructed MONGO_URI from components using {protocol}.")
            elif host:
                 mongo_uri = f"mongodb://{host}"
                 logging.info("Constructed MONGO_URI using host only.")
        
        if not mongo_uri:
            logging.error("MONGO_URI could not be determined from environment variables.")
        else:
            logging.info("MONGO_URI found/constructed.")
        
        client = AsyncIOMotorClient(mongo_uri)
        logging.info("AsyncIOMotorClient created.")
        
        db_name = os.getenv("MONGO_DB_NAME", "quiz_db")
        db = client[db_name]
        
        await init_beanie(database=db, document_models=[Quiz])
        logging.info(f"Beanie initialized successfully with database: {db_name}")
    except Exception as e:
        logging.error(f"Failed to initialize database: {e}")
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
    logging.info(f"Received create_quiz request for title: {quiz.title}")
    try:
        await quiz.insert()
        logging.info(f"Quiz '{quiz.title}' inserted successfully with ID: {quiz.id}")
        return quiz
    except Exception as e:
        logging.error(f"Error inserting quiz: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/quizzes", response_model=List[Quiz])
async def get_quizzes():
    quizzes = await Quiz.find_all().to_list()
    return quizzes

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