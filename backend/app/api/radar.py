from fastapi import APIRouter

router = APIRouter(prefix="/radar", tags=["radar"])


@router.get("/{case_id}")
def alerts(case_id: str) -> list[dict[str, str]]:
    return []
