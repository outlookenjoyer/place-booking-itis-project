import casbin
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dishka import make_async_container
from dishka.integrations.fastapi import setup_dishka
from contextlib import asynccontextmanager
from prometheus_fastapi_instrumentator import Instrumentator

from src.presentation.http.routes.router import router
from src.application.ioc import ApplicationProvider
from src.infrastructure.ioc import InfrastructureProvider
from src.infrastructure.repository.ioc import RepositoryProvider
from src.presentation.http.middlewares import auth_middleware

from src.infrastructure.db.tables import Base
from src.config import settings
from sqlalchemy.ext.asyncio import create_async_engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    enforcer = casbin.Enforcer("src/infrastructure/auth/model.conf", "src/infrastructure/auth/policy.csv")
    app.state.enforcer = enforcer
    
    engine = create_async_engine(settings.DATABASE_URL)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()
    yield

app = FastAPI(
    title="Office Workplaces API",
    version="1.0.0",
    description="Backend for place booking",
    lifespan=lifespan
)

Instrumentator().instrument(app).expose(app)

app.middleware("http")(auth_middleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)

container = make_async_container(
    InfrastructureProvider(),
    RepositoryProvider(),
    ApplicationProvider()
)
setup_dishka(container, app)
