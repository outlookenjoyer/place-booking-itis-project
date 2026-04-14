from fastapi import Request
from fastapi.security import HTTPBearer

from src.infrastructure.auth.security import decode_access_token
from src.application.user.dto import UserResponseDto
from src.domain.entities import UserRole

security = HTTPBearer()

async def get_current_user_from_token(request: Request) -> UserResponseDto | None:
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        return None
    
    token = auth_header.split(" ")[1]
    payload = decode_access_token(token)
    
    if not payload:
        return None
    
    user_id: str | None = payload.get("sub")
    role: str | None = payload.get("role")
    username: str = payload.get("username", "")
    name: str = payload.get("name", "Unknown")
    
    if user_id is None or role is None:
        return None
    
    return UserResponseDto(id=user_id, username=username, role=UserRole(role), name=name)

async def auth_middleware(request: Request, call_next):
    user = await get_current_user_from_token(request)
    request.state.user = user
    response = await call_next(request)
    return response
