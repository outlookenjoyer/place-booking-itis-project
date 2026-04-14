from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel
from src.domain.entities import UserRole

class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

class UserCreateDto(CamelModel):
    username: str
    password: str
    name: str
    role: UserRole = UserRole.employee

class UserResponseDto(CamelModel):
    id: str
    username: str
    role: UserRole
    name: str
