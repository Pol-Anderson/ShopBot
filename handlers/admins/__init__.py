from aiogram import Router

from .product_add import router as product_add_router
from .product_delete import router as product_delete_router

router = Router()
router.include_router(product_add_router)
router.include_router(product_delete_router)
