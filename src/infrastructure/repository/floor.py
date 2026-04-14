from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.domain.entities import Floor, FloorPlanStyle
from src.application.floor.interfaces import IFloorRepository
from src.infrastructure.db.tables import FloorTable

class FloorRepository(IFloorRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self) -> list[Floor]:
        result = await self.session.execute(select(FloorTable))
        tables = result.scalars().all()
        return [self._to_domain(t) for t in tables]

    async def get_by_id(self, floor_id: str) -> Floor | None:
        result = await self.session.execute(select(FloorTable).where(FloorTable.id == floor_id))
        table = result.scalar_one_or_none()
        return self._to_domain(table) if table else None

    def _to_domain(self, table: FloorTable) -> Floor:
        return Floor(
            id=table.id,
            name=table.name,
            map_width=table.map_width,
            map_height=table.map_height,
            background_image=table.background_image,
            zones=table.zones,
            corridors=table.corridors,
            plan_style=FloorPlanStyle(**table.plan_style) if table.plan_style else None,
        )
