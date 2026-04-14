from enum import Enum
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

class WorkplaceStatus(str, Enum):
    free = "free"
    occupied = "occupied"
    blocked = "blocked"

class BookingStatus(str, Enum):
    active = "active"
    cancelled = "cancelled"

class UserRole(str, Enum):
    employee = "employee"
    admin = "admin"

class WorkplacePosition(CamelModel):
    x: float
    y: float

class FloorZone(CamelModel):
    id: str
    section: str
    title: str
    kind: str
    x: float
    y: float
    w: float
    h: float

class FloorCorridor(CamelModel):
    id: str
    x: float
    y: float
    w: float
    h: float

class FloorPlanStyle(CamelModel):
    surface_background: str
    surface_border_color: str
    surface_shadow: str
    grid_color: str
    zone_background: str
    zone_border_color: str
    zone_title_color: str
    section_badge_background: str
    section_badge_text_color: str
    corridor_background: str
    corridor_border_color: str
    legend_background: str
    legend_border_color: str
    legend_title_color: str
    legend_text_color: str
    scrollbar_thumb_color: str

class Floor(CamelModel):
    id: str
    name: str
    map_width: float
    map_height: float
    background_image: str | None = None
    zones: list[FloorZone | None] = None
    corridors: list[FloorCorridor | None] = None
    plan_style: FloorPlanStyle | None = None

class Workplace(CamelModel):
    id: str
    code: str
    name: str
    has_monitor: bool
    status: WorkplaceStatus
    position: WorkplacePosition
    floor_id: str

class Booking(CamelModel):
    id: str
    workplace_id: str
    user_id: str
    date: str
    start_time: str
    end_time: str
    status: BookingStatus

class User(CamelModel):
    id: str
    username: str
    role: UserRole
    name: str
    hashed_password: str
