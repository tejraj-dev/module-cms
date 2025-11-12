"""
GraphQL queries for CMS module.
"""
import graphene
from .types import (
    PageType, BlockType, MenuType, MenuItemType,
    SliderType, SlideType
)
from modules.cms.models import (
    Page, Block, Menu, MenuItem, Slider, Slide
)


class Query(graphene.ObjectType):
    """GraphQL queries for CMS module."""

    # Pages
    all_pages = graphene.List(PageType, description="Get all CMS pages")
    page = graphene.Field(PageType, id=graphene.Int(), description="Get page by ID")
    page_by_url_key = graphene.Field(PageType, url_key=graphene.String(required=True), description="Get page by URL key")
    published_pages = graphene.List(PageType, description="Get all published pages")

    def resolve_all_pages(self, info):
        return Page.objects.select_related('channel').prefetch_related('translations')

    def resolve_page(self, info, id):
        try:
            return Page.objects.select_related('channel').prefetch_related('translations').get(pk=id)
        except Page.DoesNotExist:
            return None

    def resolve_page_by_url_key(self, info, url_key):
        try:
            return Page.objects.select_related('channel').prefetch_related('translations').get(url_key=url_key)
        except Page.DoesNotExist:
            return None

    def resolve_published_pages(self, info):
        return Page.objects.filter(status='published').select_related('channel').prefetch_related('translations')

    # Blocks
    all_blocks = graphene.List(BlockType, description="Get all content blocks")
    block = graphene.Field(BlockType, id=graphene.Int(), description="Get block by ID")
    block_by_identifier = graphene.Field(BlockType, identifier=graphene.String(required=True), description="Get block by identifier")
    active_blocks = graphene.List(BlockType, description="Get all active blocks")

    def resolve_all_blocks(self, info):
        return Block.objects.prefetch_related('channels', 'translations')

    def resolve_block(self, info, id):
        try:
            return Block.objects.prefetch_related('channels', 'translations').get(pk=id)
        except Block.DoesNotExist:
            return None

    def resolve_block_by_identifier(self, info, identifier):
        try:
            return Block.objects.prefetch_related('channels', 'translations').get(identifier=identifier)
        except Block.DoesNotExist:
            return None

    def resolve_active_blocks(self, info):
        return Block.objects.filter(is_active=True).prefetch_related('channels', 'translations')

    # Menus
    all_menus = graphene.List(MenuType, description="Get all menus")
    menu = graphene.Field(MenuType, id=graphene.Int(), description="Get menu by ID")
    menu_by_identifier = graphene.Field(MenuType, identifier=graphene.String(required=True), description="Get menu by identifier")
    active_menus = graphene.List(MenuType, description="Get all active menus")

    def resolve_all_menus(self, info):
        return Menu.objects.select_related('channel').prefetch_related('items__translations')

    def resolve_menu(self, info, id):
        try:
            return Menu.objects.select_related('channel').prefetch_related('items__translations').get(pk=id)
        except Menu.DoesNotExist:
            return None

    def resolve_menu_by_identifier(self, info, identifier):
        try:
            return Menu.objects.select_related('channel').prefetch_related('items__translations').get(identifier=identifier)
        except Menu.DoesNotExist:
            return None

    def resolve_active_menus(self, info):
        return Menu.objects.filter(is_active=True).select_related('channel').prefetch_related('items__translations')

    # Sliders
    all_sliders = graphene.List(SliderType, description="Get all sliders")
    slider = graphene.Field(SliderType, id=graphene.Int(), description="Get slider by ID")
    slider_by_identifier = graphene.Field(SliderType, identifier=graphene.String(required=True), description="Get slider by identifier")
    active_sliders = graphene.List(SliderType, description="Get all active sliders")

    def resolve_all_sliders(self, info):
        return Slider.objects.prefetch_related('channels', 'slides__translations')

    def resolve_slider(self, info, id):
        try:
            return Slider.objects.prefetch_related('channels', 'slides__translations').get(pk=id)
        except Slider.DoesNotExist:
            return None

    def resolve_slider_by_identifier(self, info, identifier):
        try:
            return Slider.objects.prefetch_related('channels', 'slides__translations').get(identifier=identifier)
        except Slider.DoesNotExist:
            return None

    def resolve_active_sliders(self, info):
        return Slider.objects.filter(is_active=True).prefetch_related('channels', 'slides__translations')
