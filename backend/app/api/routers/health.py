from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", summary="Работает ли API")
def health() -> dict[str, str]:
    return {"status": "ok"}
