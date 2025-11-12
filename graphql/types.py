"""
GraphQL types for CMS module.
"""
import graphene
from graphene_django import DjangoObjectType
from modules.cms.models import (
    Page, PageTranslation, Block, BlockTranslation,
    Menu, MenuItem, MenuItemTranslation,
    Slider, Slide, SlideTranslation
)


class PageTranslationType(DjangoObjectType):
    class Meta:
        model = PageTranslation
        fields = '__all__'


class PageType(DjangoObjectType):
    class Meta:
        model = Page
        fields = '__all__'


class BlockTranslationType(DjangoObjectType):
    class Meta:
        model = BlockTranslation
        fields = '__all__'


class BlockType(DjangoObjectType):
    class Meta:
        model = Block
        fields = '__all__'


class MenuItemTranslationType(DjangoObjectType):
    class Meta:
        model = MenuItemTranslation
        fields = '__all__'


class MenuItemType(DjangoObjectType):
    class Meta:
        model = MenuItem
        fields = '__all__'


class MenuType(DjangoObjectType):
    class Meta:
        model = Menu
        fields = '__all__'


class SlideTranslationType(DjangoObjectType):
    class Meta:
        model = SlideTranslation
        fields = '__all__'


class SlideType(DjangoObjectType):
    class Meta:
        model = Slide
        fields = '__all__'


class SliderType(DjangoObjectType):
    class Meta:
        model = Slider
        fields = '__all__'
