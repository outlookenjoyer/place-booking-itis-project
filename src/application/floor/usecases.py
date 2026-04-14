from src.domain.entities import Floor
from .interfaces import IFloorRepository

class FloorService:
    def __init__(self, repo: IFloorRepository):
        self.repo = repo

    async def get_all(self) -> list[Floor]:
        return await self.repo.get_all()

    async def get_by_id(self, floor_id: str) -> Floor | None:
        return await self.repo.get_by_id(floor_id)
