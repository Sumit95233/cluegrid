from pydantic import BaseModel


class EvidenceChunk(BaseModel):
    id: str
    source: str
    quote: str
    page: int | None = None
    timestamp: float | None = None
