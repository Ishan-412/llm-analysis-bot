from fastapi import FastAPI, HTTPException
from app.models.quiz_models import SolveRequest, SolveResponse
from app.solver.router import solve_quiz
from app.config import SECRET

app = FastAPI()


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/solve", response_model=SolveResponse)
async def solve(request: SolveRequest):
    # Validate secret
    if request.secret != SECRET:
        raise HTTPException(status_code=403, detail="Invalid secret")

    # Solve quiz
    return await solve_quiz(request)
