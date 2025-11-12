"""
API views for CMS module.
"""
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters import rest_framework as filters
from modules.cms.models import (
    Page, PageTranslation, Block, BlockTranslation,
    Menu, MenuItem, MenuItemTranslation,
    Slider, Slide, SlideTranslation
)
from .serializers import (
    PageSerializer, PageTranslationSerializer,
    BlockSerializer, BlockTranslationSerializer,
    MenuSerializer, MenuItemSerializer, MenuItemTranslationSerializer,
    SliderSerializer, SlideSerializer, SlideTranslationSerializer
)


class PageViewSet(viewsets.ModelViewSet):
    """ViewSet for CMS pages."""
    queryset = Page.objects.select_related('channel', 'created_by').prefetch_related('translations')
    serializer_class = PageSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['url_key', 'status', 'template', 'is_homepage', 'channel']
    search_fields = ['url_key', 'translations__title', 'translations__content']
    ordering_fields = ['url_key', 'created_at', 'published_at']
    ordering = ['-created_at']

    @action(detail=False, methods=['get'])
    def published(self, request):
        """Get all published pages."""
        pages = self.queryset.filter(status='published')
        serializer = self.get_serializer(pages, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def publish(self, request, pk=None):
        """Publish a page."""
        page = self.get_object()
        page.status = 'published'
        page.save()
        return Response({'status': 'success', 'message': 'Page published'})


class PageTranslationViewSet(viewsets.ModelViewSet):
    """ViewSet for page translations."""
    queryset = PageTranslation.objects.select_related('page', 'locale')
    serializer_class = PageTranslationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['page', 'locale']
    ordering = ['page', 'locale']


class BlockViewSet(viewsets.ModelViewSet):
    """ViewSet for content blocks."""
    queryset = Block.objects.prefetch_related('channels', 'translations')
    serializer_class = BlockSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['identifier', 'type', 'is_active']
    search_fields = ['identifier', 'translations__title', 'translations__content']
    ordering_fields = ['identifier', 'sort_order', 'created_at']
    ordering = ['sort_order']

    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get all active blocks."""
        blocks = self.queryset.filter(is_active=True)
        serializer = self.get_serializer(blocks, many=True)
        return Response(serializer.data)


class BlockTranslationViewSet(viewsets.ModelViewSet):
    """ViewSet for block translations."""
    queryset = BlockTranslation.objects.select_related('block', 'locale')
    serializer_class = BlockTranslationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['block', 'locale']
    ordering = ['block', 'locale']


class MenuViewSet(viewsets.ModelViewSet):
    """ViewSet for navigation menus."""
    queryset = Menu.objects.select_related('channel').prefetch_related('items__translations')
    serializer_class = MenuSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['identifier', 'position', 'channel', 'is_active']
    search_fields = ['identifier']
    ordering_fields = ['identifier', 'position', 'created_at']
    ordering = ['position', 'identifier']

    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get all active menus."""
        menus = self.queryset.filter(is_active=True)
        serializer = self.get_serializer(menus, many=True)
        return Response(serializer.data)


class MenuItemViewSet(viewsets.ModelViewSet):
    """ViewSet for menu items."""
    queryset = MenuItem.objects.select_related('menu', 'parent', 'page').prefetch_related('translations', 'children')
    serializer_class = MenuItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['menu', 'parent', 'type', 'is_active']
    ordering_fields = ['menu', 'sort_order']
    ordering = ['menu', 'sort_order']


class MenuItemTranslationViewSet(viewsets.ModelViewSet):
    """ViewSet for menu item translations."""
    queryset = MenuItemTranslation.objects.select_related('menu_item', 'locale')
    serializer_class = MenuItemTranslationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['menu_item', 'locale']
    ordering = ['menu_item', 'locale']


class SliderViewSet(viewsets.ModelViewSet):
    """ViewSet for sliders."""
    queryset = Slider.objects.prefetch_related('channels', 'slides__translations')
    serializer_class = SliderSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['identifier', 'is_active', 'autoplay']
    search_fields = ['identifier']
    ordering_fields = ['identifier', 'created_at']
    ordering = ['identifier']

    @action(detail=False, methods=['get'])
    def active(self, request):
        """Get all active sliders."""
        sliders = self.queryset.filter(is_active=True)
        serializer = self.get_serializer(sliders, many=True)
        return Response(serializer.data)


class SlideViewSet(viewsets.ModelViewSet):
    """ViewSet for slides."""
    queryset = Slide.objects.select_related('slider').prefetch_related('translations')
    serializer_class = SlideSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['slider', 'is_active']
    ordering_fields = ['slider', 'sort_order']
    ordering = ['slider', 'sort_order']


class SlideTranslationViewSet(viewsets.ModelViewSet):
    """ViewSet for slide translations."""
    queryset = SlideTranslation.objects.select_related('slide', 'locale')
    serializer_class = SlideTranslationSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ['slide', 'locale']
    ordering = ['slide', 'locale']
