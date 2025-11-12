"""
Serializers for CMS API.
"""
from rest_framework import serializers
from modules.cms.models import (
    Page, PageTranslation, Block, BlockTranslation,
    Menu, MenuItem, MenuItemTranslation,
    Slider, Slide, SlideTranslation
)


# Pages
class PageTranslationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PageTranslation
        fields = '__all__'


class PageSerializer(serializers.ModelSerializer):
    translations = PageTranslationSerializer(many=True, read_only=True)
    channel_code = serializers.CharField(source='channel.code', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    template_display = serializers.CharField(source='get_template_display', read_only=True)
    
    class Meta:
        model = Page
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


# Blocks
class BlockTranslationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlockTranslation
        fields = '__all__'


class BlockSerializer(serializers.ModelSerializer):
    translations = BlockTranslationSerializer(many=True, read_only=True)
    type_display = serializers.CharField(source='get_type_display', read_only=True)
    
    class Meta:
        model = Block
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


# Menus
class MenuItemTranslationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItemTranslation
        fields = '__all__'


class MenuItemSerializer(serializers.ModelSerializer):
    translations = MenuItemTranslationSerializer(many=True, read_only=True)
    type_display = serializers.CharField(source='get_type_display', read_only=True)
    children_count = serializers.SerializerMethodField()
    
    class Meta:
        model = MenuItem
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
    
    def get_children_count(self, obj):
        return obj.children.count()


class MenuSerializer(serializers.ModelSerializer):
    items = MenuItemSerializer(many=True, read_only=True)
    position_display = serializers.CharField(source='get_position_display', read_only=True)
    channel_code = serializers.CharField(source='channel.code', read_only=True)
    
    class Meta:
        model = Menu
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


# Sliders
class SlideTranslationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SlideTranslation
        fields = '__all__'


class SlideSerializer(serializers.ModelSerializer):
    translations = SlideTranslationSerializer(many=True, read_only=True)
    slider_identifier = serializers.CharField(source='slider.identifier', read_only=True)
    
    class Meta:
        model = Slide
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class SliderSerializer(serializers.ModelSerializer):
    slides = SlideSerializer(many=True, read_only=True)
    
    class Meta:
        model = Slider
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
