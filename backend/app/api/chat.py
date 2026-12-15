from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str


@router.post("/{case_id}")
def chat(case_id: str, request: ChatRequest) -> dict[str, str]:
    return {"case_id": case_id, "answer": "Investigation tools will analyze: " + request.message}
