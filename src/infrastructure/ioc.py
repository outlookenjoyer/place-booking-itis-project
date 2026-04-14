from typing import AsyncIterable
from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

from src.config import settings
from src.application.common.interfaces import IUnitOfWork
from .db.uow import SQLAlchemyUnitOfWork

class InfrastructureProvider(Provider):
    @provide(scope=Scope.APP)
    def engine(self) -> async_sessionmaker[AsyncSession]:
        engine = create_async_engine(settings.DATABASE_URL)
        return async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

    @provide(scope=Scope.REQUEST)
    async def session(self, sessionmaker: async_sessionmaker[AsyncSession]) -> AsyncIterable[AsyncSession]:
        async with sessionmaker() as session:
            yield session

    uow = provide(SQLAlchemyUnitOfWork, scope=Scope.REQUEST, provides=IUnitOfWork)
