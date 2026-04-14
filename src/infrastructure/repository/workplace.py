from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from src.domain.entities import Workplace, WorkplaceStatus, WorkplacePosition
from src.application.workplace.interfaces import IWorkplaceRepository
from src.infrastructure.db.tables import WorkplaceTable

class WorkplaceRepository(IWorkplaceRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_all(self, floor_id: str | None = None) -> list[Workplace]:
        query = select(WorkplaceTable)
        if floor_id:
            query = query.where(WorkplaceTable.floor_id == floor_id)
        result = await self.session.execute(query)
        tables = result.scalars().all()
        return [self._to_domain(t) for t in tables]

    async def get_by_id(self, workplace_id: str) -> Workplace | None:
        result = await self.session.execute(select(WorkplaceTable).where(WorkplaceTable.id == workplace_id))
        table = result.scalar_one_or_none()
        return self._to_domain(table) if table else None

    async def create(self, workplace: Workplace) -> Workplace:
        table = WorkplaceTable(
            id=workplace.id,
            code=workplace.code,
            name=workplace.name,
            has_monitor=workplace.has_monitor,
            status=workplace.status.value,
            position=workplace.position.model_dump(by_alias=False),
            floor_id=workplace.floor_id,
        )
        self.session.add(table)
        await self.session.flush()
        return workplace

    async def update(self, workplace: Workplace) -> Workplace:
        result = await self.session.execute(select(WorkplaceTable).where(WorkplaceTable.id == workplace.id))
        table = result.scalar_one()
        table.code = workplace.code
        table.name = workplace.name
        table.has_monitor = workplace.has_monitor
        table.status = workplace.status.value
        table.position = workplace.position.model_dump(by_alias=False)
        table.floor_id = workplace.floor_id
        await self.session.flush()
        return workplace

    async def delete(self, workplace_id: str) -> bool:
        result = await self.session.execute(delete(WorkplaceTable).where(WorkplaceTable.id == workplace_id))
        await self.session.flush()
        return result.rowcount > 0

    def _to_domain(self, table: WorkplaceTable) -> Workplace:
        return Workplace(
            id=table.id,
            code=table.code,
            name=table.name,
            has_monitor=table.has_monitor,
            status=WorkplaceStatus(table.status),
            position=WorkplacePosition(**table.position),
            floor_id=table.floor_id,
        )
