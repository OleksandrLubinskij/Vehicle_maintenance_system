from fastapi import Depends, APIRouter, Response, HTTPException, status
from app.schemas import ResetPassword, UserLogin, UserCreate
from api.v1.auth.dependencies import get_current_user
from api.v1.auth.exceptions import InvalidPasswordError
from services.users.user_service import UserService
from services.users.fabric_users import get_user_service
from api.v1.auth.api_auth import AuthFacade
from api.v1.auth.dependencies import RoleChecker

allow_admin_only = RoleChecker(["Admin"])
router = APIRouter()

@router.get("/", dependencies=[Depends(allow_admin_only)])
async def read_all_users(user_service: UserService = Depends(get_user_service)):

    return await user_service.fetch_all()

@router.post("/login")
async def login(response: Response,
                user_data: UserLogin,
                auth_facade: AuthFacade = Depends()):
    await auth_facade.login_user(response=response,
                                 user_data=user_data)
    
@router.get("/logout")
async def logout(response: Response,
                 auth_facade: AuthFacade = Depends()):
    await auth_facade.logout_user(response=response)

@router.post("/register")
async def register(new_user_data: UserCreate,
                   auth_facade: AuthFacade = Depends()):
    await auth_facade.register_user(new_user_data)

@router.get("/get_me")
async def get_me(current_user = Depends(get_current_user)):
    return current_user

@router.get("/{id}")
async def read_user(id: int, user_service: UserService = Depends(get_user_service)):
    return await user_service.fetch_by_id(id)

@router.patch("/edit_password")
async def edit_user_password(passwords: ResetPassword, 
                             user_service: UserService = Depends(get_user_service),
                             current_user = Depends(get_current_user)):
    try:
        await user_service.update_user_password(id=current_user.id, 
                                                passwords=passwords, 
                                                current_password=current_user.password)
    except InvalidPasswordError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"code": 0, "message": "Старий пароль неправильний!"})
