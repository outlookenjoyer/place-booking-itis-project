from fastapi import APIRouter, HTTPException, Query, Request, Depends
from dishka.integrations.fastapi import FromDishka, DishkaRoute
from typing import List, Optional

from src.domain.entities import Booking
from src.application.booking.dto import CreateBookingDto
from src.application.booking.usecases import BookingService
from src.presentation.http.decorators import require_permissions
from src.presentation.http.middlewares import security

router = APIRouter(route_class=DishkaRoute, tags=["Bookings"], dependencies=[Depends(security)])
@router.get("/bookings", response_model=list[Booking])
@require_permissions()
async def get_bookings(request: Request, service: FromDishka[BookingService], user_id: str | None = Query(None, alias="userId")):
    return await service.get_all(user_id)

@router.post("/bookings", response_model=Booking, status_code=201)
@require_permissions()
async def create_booking(request: Request, dto: CreateBookingDto, service: FromDishka[BookingService]):
    try:
        return await service.create(dto)
    except ValueError as e:
        if str(e) == "Workplace not found":
            raise HTTPException(status_code=404, detail={"message": str(e)})
        raise HTTPException(status_code=400, detail={"message": str(e)})

@router.patch("/bookings/{booking_id}/cancel", response_model=Booking)
@require_permissions()
async def cancel_booking(request: Request, booking_id: str, service: FromDishka[BookingService]):
    booking = await service.cancel(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking
