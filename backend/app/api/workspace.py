from fastapi import APIRouter

router = APIRouter(prefix="/workspace", tags=["workspace"])


@router.get("/{case_id}")
def workspace(case_id: str) -> dict[str, object]:
    return {"case_id": case_id, "entities": [], "relations": [], "timeline": []}
