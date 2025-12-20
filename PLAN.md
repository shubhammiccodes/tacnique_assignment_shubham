# Quiz Management System Plan

## Objective
Build a production-ready MVP for creating and taking quizzes.

## Tech Stack
- **Frontend:** React (Vite) + Tailwind CSS
- **Backend:** FastAPI (Python)
- **Database:** MongoDB (Atlas) with Beanie ODM


## API Structure
- `POST /api/quizzes`: Save quiz.
- `GET /api/quizzes/{id}`: Fetch quiz.
- `POST /api/quizzes/{id}/solve`: specific logic to grade text answers .

## Trade-offs
- **No Auth:** To fit the 2-hour window, Admin routes are unprotected.
- **Validation:** Basic client-side validation; Backend handles core logic.


## Data Model 
- **Question Types:**
  - `mcq`: Has options, single correct answer.


## Reflection
If I had more time, I would:
1. Improve validation (ensure correct answer matches one of the options).
2. Add Authentication for the Admin panel.
3. Deploy to Vercel (Frontend) and Render (Backend).  