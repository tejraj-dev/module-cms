"""
URL configuration for CMS API.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PageViewSet, PageTranslationViewSet,
    BlockViewSet, BlockTranslationViewSet,
    MenuViewSet, MenuItemViewSet, MenuItemTranslationViewSet,
    SliderViewSet, SlideViewSet, SlideTranslationViewSet
)

router = DefaultRouter()

# Pages
router.register(r'pages', PageViewSet, basename='page')
router.register(r'page-translations', PageTranslationViewSet, basename='pagetranslation')

# Blocks
router.register(r'blocks', BlockViewSet, basename='block')
router.register(r'block-translations', BlockTranslationViewSet, basename='blocktranslation')

# Menus
router.register(r'menus', MenuViewSet, basename='menu')
router.register(r'menu-items', MenuItemViewSet, basename='menuitem')
router.register(r'menu-item-translations', MenuItemTranslationViewSet, basename='menuitemtranslation')

# Sliders
router.register(r'sliders', SliderViewSet, basename='slider')
router.register(r'slides', SlideViewSet, basename='slide')
router.register(r'slide-translations', SlideTranslationViewSet, basename='slidetranslation')

urlpatterns = [
    path('', include(router.urls)),
]
