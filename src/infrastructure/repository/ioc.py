from dishka import Provider, Scope, provide

from src.application.floor.interfaces import IFloorRepository
from src.application.workplace.interfaces import IWorkplaceRepository
from src.application.booking.interfaces import IBookingRepository
from src.application.user.interfaces import IUserRepository

from .floor import FloorRepository
from .workplace import WorkplaceRepository
from .booking import BookingRepository
from .user import UserRepository

class RepositoryProvider(Provider):
    floor_repo = provide(FloorRepository, scope=Scope.REQUEST, provides=IFloorRepository)
    workplace_repo = provide(WorkplaceRepository, scope=Scope.REQUEST, provides=IWorkplaceRepository)
    booking_repo = provide(BookingRepository, scope=Scope.REQUEST, provides=IBookingRepository)
    user_repo = provide(UserRepository, scope=Scope.REQUEST, provides=IUserRepository)
