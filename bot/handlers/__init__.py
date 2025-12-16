from aiogram import Router

from .login_handlers import router as login_router
from .superadmin_handlers import router as superadmin_router
from .admin_handlers import router as admin_router
from .user_handlers import router as user_router

# Общий router для включения всех хендлеров
handlers_router = Router()
handlers_router.include_router(login_router)
handlers_router.include_router(superadmin_router)
handlers_router.include_router(admin_router)
handlers_router.include_router(user_router)
