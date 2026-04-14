from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

class CreateBookingDto(CamelModel):
    workplace_id: str
    user_id: str
    date: str
    start_time: str
    end_time: str
