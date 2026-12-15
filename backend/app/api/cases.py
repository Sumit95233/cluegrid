from fastapi import APIRouter

router = APIRouter(prefix="/cases", tags=["cases"])


@router.get("")
def list_cases() -> list[dict[str, str]]:
    return [{"id": "demo-case", "name": "₹50L Vendor Fraud"}]


@router.post("")
def create_case(payload: dict[str, str]) -> dict[str, str]:
    return {"id": "demo-case", "name": payload.get("name", "Untitled Case")}
