from functools import wraps
from fastapi import Request, HTTPException, status
from typing import Callable, Any

def require_permissions() -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args: Any, **kwargs: Any):
            request: Request = kwargs.get('request')
            if not request:
                for arg in args:
                    if isinstance(arg, Request):
                        request = arg
                        break
            if not request:
                raise HTTPException(status_code=500, detail="Request object not found for permission check")
            
            user = getattr(request.state, "user", None)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Not authenticated"
                )
            
            enforcer = request.app.state.enforcer
            sub = user.role.value
            obj = request.url.path
            act = request.method
            
            if not enforcer.enforce(sub, obj, act):
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Not enough permissions"
                )
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator