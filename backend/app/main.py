from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import cases, ingest, workspace, radar, chat, evidence, reports

app = FastAPI(title="ClueGrid API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cases.router)
app.include_router(ingest.router)
app.include_router(workspace.router)
app.include_router(radar.router)
app.include_router(chat.router)
app.include_router(evidence.router)
app.include_router(reports.router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
