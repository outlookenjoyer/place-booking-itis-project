from fastapi import APIRouter

router = APIRouter(tags=["healthcheck"])

@router.get("/health")
async def health_check():
    return {"status": "ok"}
