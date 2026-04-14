from fastapi import APIRouter, HTTPException, Depends, Request
from dishka.integrations.fastapi import FromDishka, DishkaRoute
from fastapi.security import OAuth2PasswordRequestForm

from src.application.user.dto import UserCreateDto, UserResponseDto
from src.application.user.usecases import UserService
from src.infrastructure.auth.security import create_access_token
from src.presentation.http.decorators import require_permissions
from src.presentation.http.middlewares import security

router = APIRouter(route_class=DishkaRoute, tags=["User"])

@router.post("/register", response_model=UserResponseDto, status_code=201)
async def register(dto: UserCreateDto, service: FromDishka[UserService]):
    try:
        user = await service.register(dto)
        return UserResponseDto(id=user.id, username=user.username, role=user.role, name=user.name)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login")
async def login(service: FromDishka[UserService], form_data: OAuth2PasswordRequestForm = Depends()):
    user = await service.authenticate(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
        
    access_token = create_access_token(
        data={"sub": user.id, "role": user.role.value, "username": user.username, "name": user.name}
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=UserResponseDto, dependencies=[Depends(security)])
@require_permissions()
async def get_me(request: Request):
    return request.state.user
