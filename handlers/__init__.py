from aiogram import Router

from .admins import router as admins_router
from .users.start import router as start_router
from .users.help import router as help_router
from .users.products import router as products_router
from .users.cart import router as cart_router
from .users.echo import router as echo_router

router = Router()

router.include_router(admins_router)
router.include_router(start_router)
router.include_router(help_router)
router.include_router(products_router)
router.include_router(cart_router)
router.include_router(echo_router)
