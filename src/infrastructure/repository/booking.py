from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.domain.entities import Booking, BookingStatus
from src.application.booking.interfaces import IBookingRepository
from src.infrastructure.db.tables import BookingTable

class BookingRepository(IBookingRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self, user_id: str | None = None) -> list[Booking]:
        query = select(BookingTable)
        if user_id:
            query = query.where(BookingTable.user_id == user_id)
        result = await self.session.execute(query)
        tables = result.scalars().all()
        return [self._to_domain(t) for t in tables]

    async def get_by_id(self, booking_id: str) -> Booking | None:
        result = await self.session.execute(select(BookingTable).where(BookingTable.id == booking_id))
        table = result.scalar_one_or_none()
        return self._to_domain(table) if table else None

    async def create(self, booking: Booking) -> Booking:
        table = BookingTable(
            id=booking.id,
            workplace_id=booking.workplace_id,
            user_id=booking.user_id,
            date=booking.date,
            start_time=booking.start_time,
            end_time=booking.end_time,
            status=booking.status.value,
        )
        self.session.add(table)
        await self.session.flush()
        return booking

    async def update(self, booking: Booking) -> Booking:
        result = await self.session.execute(select(BookingTable).where(BookingTable.id == booking.id))
        table = result.scalar_one()
        table.status = booking.status.value
        await self.session.flush()
        return booking

    def _to_domain(self, table: BookingTable) -> Booking:
        return Booking(
            id=table.id,
            workplace_id=table.workplace_id,
            user_id=table.user_id,
            date=table.date,
            start_time=table.start_time,
            end_time=table.end_time,
            status=BookingStatus(table.status),
        )
