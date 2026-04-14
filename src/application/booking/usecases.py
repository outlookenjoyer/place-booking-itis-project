import uuid
from src.domain.entities import Booking, BookingStatus, WorkplaceStatus
from src.application.common.interfaces import IUnitOfWork
from .interfaces import IBookingRepository
from src.application.workplace.interfaces import IWorkplaceRepository
from .dto import CreateBookingDto

class BookingService:
    def __init__(self, booking_repo: IBookingRepository, workplace_repo: IWorkplaceRepository, uow: IUnitOfWork):
        self.booking_repo = booking_repo
        self.workplace_repo = workplace_repo
        self.uow = uow

    async def get_all(self, user_id: str | None = None) -> list[Booking]:
        return await self.booking_repo.get_all(user_id)

    async def get_by_id(self, booking_id: str) -> Booking | None:
        return await self.booking_repo.get_by_id(booking_id)

    async def create(self, dto: CreateBookingDto) -> Booking:
        async with self.uow:
            wp = await self.workplace_repo.get_by_id(dto.workplace_id)
            if not wp:
                raise ValueError("Workplace not found")
            
            if wp.status in [WorkplaceStatus.blocked, WorkplaceStatus.occupied]:
                raise ValueError("Workplace is not available")
            
            existing_bookings = await self.booking_repo.get_all()
            for b in existing_bookings:
                if b.workplace_id == dto.workplace_id and b.date == dto.date and b.status == BookingStatus.active:
                    if (dto.start_time < b.end_time and dto.end_time > b.start_time):
                        raise ValueError("Booking conflict")
            
            booking = Booking(
                id=str(uuid.uuid4()),
                status=BookingStatus.active,
                **dto.model_dump()
            )
            created = await self.booking_repo.create(booking)
            await self.uow.commit()
            return created

    async def cancel(self, booking_id: str) -> Booking | None:
        async with self.uow:
            booking = await self.booking_repo.get_by_id(booking_id)
            if not booking:
                return None
            b_dict = booking.model_dump()
            b_dict["status"] = BookingStatus.cancelled
            updated_b = Booking(**b_dict)
            await self.booking_repo.update(updated_b)
            await self.uow.commit()
            return updated_b
