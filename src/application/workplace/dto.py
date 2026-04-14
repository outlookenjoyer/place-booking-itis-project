from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from src.domain.entities import WorkplaceStatus, WorkplacePosition

class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

class CreateWorkplaceDto(CamelModel):
    code: str
    name: str
    has_monitor: bool
    status: WorkplaceStatus
    position: WorkplacePosition
    floor_id: str

class UpdateWorkplaceDto(CamelModel):
    code: str | None = None
    name: str | None = None
    has_monitor: bool | None = None
    status: WorkplaceStatus | None = None
    position: WorkplacePosition | None = None
    floor_id: str | None = None
