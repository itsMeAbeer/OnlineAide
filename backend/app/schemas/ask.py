from pydantic import BaseModel


class AskRequest(BaseModel):
    question: str
    website: str
    top_k: int = 5