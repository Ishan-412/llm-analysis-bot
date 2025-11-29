from pydantic import BaseModel


class SolveRequest(BaseModel):
    email: str
    secret: str
    url: str


class SolveResponse(BaseModel):
    correct: bool | None = None
    url: str | None = None
    reason: str | None = None
