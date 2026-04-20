from fastapi import APIRouter

from .floor import router as floor_router
from .workplace import router as workplace_router
from .booking import router as booking_router
from .user import router as user_router
from .health import router as health_router

router = APIRouter()

router.include_router(floor_router)
router.include_router(workplace_router)
router.include_router(booking_router)
router.include_router(user_router)
router.include_router(health_router)
