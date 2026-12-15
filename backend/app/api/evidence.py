from fastapi import APIRouter

router = APIRouter(prefix="/evidence", tags=["evidence"])


@router.get("/{evidence_id}")
def evidence(evidence_id: str) -> dict[str, str]:
    return {"id": evidence_id, "status": "available"}
