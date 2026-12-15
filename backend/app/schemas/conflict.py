from pydantic import BaseModel


class Conflict(BaseModel):
    id: str
    claim: str
    proof: str
    severity: str = "medium"
