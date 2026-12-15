from fastapi import APIRouter, UploadFile, File

router = APIRouter(prefix="/ingest", tags=["ingestion"])


@router.post("/{case_id}")
async def upload(case_id: str, file: UploadFile = File(...)) -> dict[str, str]:
    return {"case_id": case_id, "filename": file.filename or "", "status": "queued"}
