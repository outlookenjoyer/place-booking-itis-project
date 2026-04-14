from fastapi import APIRouter, HTTPException, Request, Depends
from dishka.integrations.fastapi import FromDishka, DishkaRoute
from typing import List

from src.domain.entities import Floor
from src.application.floor.usecases import FloorService
from src.presentation.http.decorators import require_permissions
from src.presentation.http.middlewares import security

router = APIRouter(route_class=DishkaRoute, tags=["Floors"], dependencies=[Depends(security)])
@router.get("/floors", response_model=list[Floor])
@require_permissions()
async def get_floors(request: Request, service: FromDishka[FloorService]):
    return await service.get_all()

@router.get("/floors/{floor_id}", response_model=Floor)
@require_permissions()
async def get_floor_by_id(request: Request, floor_id: str, service: FromDishka[FloorService]):
    floor = await service.get_by_id(floor_id)
    if not floor:
        raise HTTPException(status_code=404, detail="Floor not found")
    return floor
