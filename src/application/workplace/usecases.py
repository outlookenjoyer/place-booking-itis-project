import uuid
from src.domain.entities import Workplace
from src.application.common.interfaces import IUnitOfWork
from .interfaces import IWorkplaceRepository
from .dto import CreateWorkplaceDto, UpdateWorkplaceDto

class WorkplaceService:
    def __init__(self, repo: IWorkplaceRepository, uow: IUnitOfWork):
        self.repo = repo
        self.uow = uow

    async def get_all(self, floor_id: str | None = None) -> list[Workplace]:
        return await self.repo.get_all(floor_id)

    async def get_by_id(self, workplace_id: str) -> Workplace | None:
        return await self.repo.get_by_id(workplace_id)

    async def create(self, dto: CreateWorkplaceDto) -> Workplace:
        wp = Workplace(id=str(uuid.uuid4()), **dto.model_dump())
        async with self.uow:
            created = await self.repo.create(wp)
            await self.uow.commit()
        return created

    async def update(self, workplace_id: str, dto: UpdateWorkplaceDto) -> Workplace | None:
        async with self.uow:
            wp = await self.repo.get_by_id(workplace_id)
            if not wp:
                return None
            update_data = dto.model_dump(exclude_unset=True)
            wp_dict = wp.model_dump()
            wp_dict.update(update_data)
            updated_wp = Workplace(**wp_dict)
            await self.repo.update(updated_wp)
            await self.uow.commit()
            return updated_wp

    async def delete(self, workplace_id: str) -> bool:
        async with self.uow:
            deleted = await self.repo.delete(workplace_id)
            if deleted:
                await self.uow.commit()
            return deleted
