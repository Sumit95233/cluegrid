from fastapi import APIRouter

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/{case_id}")
def report(case_id: str) -> dict[str, str]:
    return {"case_id": case_id, "format": "pdf", "status": "ready"}
