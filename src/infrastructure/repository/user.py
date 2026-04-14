from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.domain.entities import User, UserRole
from src.application.user.interfaces import IUserRepository
from src.infrastructure.db.tables import UserTable

class UserRepository(IUserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, user_id: str) -> User | None:
        result = await self.session.execute(select(UserTable).where(UserTable.id == user_id))
        table = result.scalar_one_or_none()
        if table:
            return self._to_domain(table)
        return None

    async def get_by_username(self, username: str) -> User | None:
        result = await self.session.execute(select(UserTable).where(UserTable.username == username))
        table = result.scalar_one_or_none()
        if table:
            return self._to_domain(table)
        return None

    async def create(self, user: User) -> User:
        table = UserTable(
            id=user.id,
            username=user.username,
            role=user.role.value,
            name=user.name,
            hashed_password=user.hashed_password
        )
        self.session.add(table)
        await self.session.flush()
        return user

    def _to_domain(self, table: UserTable) -> User:
        return User(
            id=table.id,
            username=table.username,
            role=UserRole(table.role),
            name=table.name,
            hashed_password=table.hashed_password
        )
