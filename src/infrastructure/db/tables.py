from sqlalchemy import Column, String, Float, Boolean, JSON, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class FloorTable(Base):
    __tablename__ = "floors"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    map_width = Column(Float, nullable=False)
    map_height = Column(Float, nullable=False)
    background_image = Column(String, nullable=True)
    zones = Column(JSON, nullable=True)
    corridors = Column(JSON, nullable=True)
    plan_style = Column(JSON, nullable=True)

class WorkplaceTable(Base):
    __tablename__ = "workplaces"
    id = Column(String, primary_key=True)
    code = Column(String, nullable=False)
    name = Column(String, nullable=False)
    has_monitor = Column(Boolean, nullable=False)
    status = Column(String, nullable=False)
    position = Column(JSON, nullable=False)
    floor_id = Column(String, ForeignKey("floors.id"), nullable=False)

class BookingTable(Base):
    __tablename__ = "bookings"
    id = Column(String, primary_key=True)
    workplace_id = Column(String, ForeignKey("workplaces.id"), nullable=False)
    user_id = Column(String, nullable=False)
    date = Column(String, nullable=False)
    start_time = Column(String, nullable=False)
    end_time = Column(String, nullable=False)
    status = Column(String, nullable=False)

class UserTable(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    role = Column(String, nullable=False)
    name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
