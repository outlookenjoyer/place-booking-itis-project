import uuid
from src.domain.entities import User
from src.application.common.interfaces import IUnitOfWork
from src.infrastructure.auth.security import get_password_hash, verify_password
from .interfaces import IUserRepository
from .dto import UserCreateDto

class UserService:
    def __init__(self, repo: IUserRepository, uow: IUnitOfWork):
        self.repo = repo
        self.uow = uow

    async def register(self, dto: UserCreateDto) -> User:
        async with self.uow:
            existing_user = await self.repo.get_by_username(dto.username)
            if existing_user:
                raise ValueError("Username already exists")
            
            user = User(
                id=str(uuid.uuid4()),
                username=dto.username,
                role=dto.role,
                name=dto.name,
                hashed_password=get_password_hash(dto.password)
            )
            created = await self.repo.create(user)
            await self.uow.commit()
            return created

    async def authenticate(self, username: str, password: str) -> User | None:
        user = await self.repo.get_by_username(username)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    async def get_by_id(self, user_id: str) -> User | None:
        return await self.repo.get_by_id(user_id)
