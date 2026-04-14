from dishka import Provider, Scope, provide

from .floor.usecases import FloorService
from .workplace.usecases import WorkplaceService
from .booking.usecases import BookingService
from .user.usecases import UserService

class ApplicationProvider(Provider):
    floor_service = provide(FloorService, scope=Scope.REQUEST)
    workplace_service = provide(WorkplaceService, scope=Scope.REQUEST)
    booking_service = provide(BookingService, scope=Scope.REQUEST)
    user_service = provide(UserService, scope=Scope.REQUEST)
