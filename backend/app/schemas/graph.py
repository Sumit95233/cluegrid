from pydantic import BaseModel, Field


class Entity(BaseModel):
    id: str
    name: str
    type: str
    aliases: list[str] = Field(default_factory=list)


class Relation(BaseModel):
    source: str
    target: str
    type: str
