from fastapi import APIRouter, HTTPException, Query, Request, Depends
from dishka.integrations.fastapi import FromDishka, DishkaRoute
from typing import List, Optional

from src.domain.entities import Workplace
from src.application.workplace.dto import CreateWorkplaceDto, UpdateWorkplaceDto
from src.application.workplace.usecases import WorkplaceService
from src.presentation.http.decorators import require_permissions
from src.presentation.http.middlewares import security

router = APIRouter(route_class=DishkaRoute, tags=["Workplaces"], dependencies=[Depends(security)])
@router.get("/workplaces", response_model=list[Workplace])
@require_permissions()
async def get_workplaces(request: Request, service: FromDishka[WorkplaceService], floor_id: str | None = Query(None, alias="floorId")):
    return await service.get_all(floor_id)

@router.post("/workplaces", response_model=Workplace, status_code=201)
@require_permissions()
async def create_workplace(request: Request, dto: CreateWorkplaceDto, service: FromDishka[WorkplaceService]):
    return await service.create(dto)

@router.patch("/workplaces/{workplace_id}", response_model=Workplace)
@require_permissions()
async def update_workplace(request: Request, workplace_id: str, dto: UpdateWorkplaceDto, service: FromDishka[WorkplaceService]):
    wp = await service.update(workplace_id, dto)
    if not wp:
        raise HTTPException(status_code=404, detail="Workplace not found")
    return wp

@router.delete("/workplaces/{workplace_id}", status_code=204)
@require_permissions()
async def delete_workplace(request: Request, workplace_id: str, service: FromDishka[WorkplaceService]):
    if not await service.delete(workplace_id):
        raise HTTPException(status_code=404, detail="Workplace not found")
