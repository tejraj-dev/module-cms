"""
Admin configuration for CMS models.
"""
from django.contrib import admin
from .models import (
    Page, PageTranslation, Block, BlockTranslation,
    Menu, MenuItem, MenuItemTranslation,
    Slider, Slide, SlideTranslation
)


# ============================================================================
# Pages Admin
# ============================================================================

class PageTranslationInline(admin.TabularInline):
    """Inline for page translations."""
    model = PageTranslation
    extra = 1
    fields = ('locale', 'title', 'content', 'meta_title', 'meta_description')


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    """Admin for CMS pages."""
    list_display = ('url_key', 'template', 'status', 'is_homepage', 'channel', 'published_at', 'created_at')
    list_filter = ('status', 'template', 'is_homepage', 'channel', 'published_at')
    search_fields = ('url_key', 'translations__title', 'translations__content')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    inlines = [PageTranslationInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('url_key', 'template', 'status', 'is_homepage', 'channel')
        }),
        ('Layout & Customization', {
            'fields': ('layout', 'custom_css', 'custom_js'),
            'classes': ('collapse',)
        }),
        ('Publishing', {
            'fields': ('published_at', 'created_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        if not change:  # New object
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


# ============================================================================
# Blocks Admin
# ============================================================================

class BlockTranslationInline(admin.TabularInline):
    """Inline for block translations."""
    model = BlockTranslation
    extra = 1
    fields = ('locale', 'title', 'content', 'link', 'link_text')


@admin.register(Block)
class BlockAdmin(admin.ModelAdmin):
    """Admin for content blocks."""
    list_display = ('identifier', 'type', 'is_active', 'sort_order', 'created_at')
    list_filter = ('type', 'is_active')
    search_fields = ('identifier', 'translations__title', 'translations__content')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('channels',)
    inlines = [BlockTranslationInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('identifier', 'type', 'channels', 'is_active', 'sort_order')
        }),
        ('Customization', {
            'fields': ('custom_css', 'custom_js'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


# ============================================================================
# Menus Admin
# ============================================================================

class MenuItemTranslationInline(admin.TabularInline):
    """Inline for menu item translations."""
    model = MenuItemTranslation
    extra = 1
    fields = ('locale', 'label', 'description')


class MenuItemInline(admin.TabularInline):
    """Inline for menu items."""
    model = MenuItem
    extra = 1
    fields = ('type', 'page', 'url', 'target', 'icon_class', 'is_active', 'sort_order')
    ordering = ('sort_order',)


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    """Admin for navigation menus."""
    list_display = ('identifier', 'position', 'channel', 'is_active', 'created_at')
    list_filter = ('position', 'is_active', 'channel')
    search_fields = ('identifier',)
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    inlines = [MenuItemInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('identifier', 'position', 'channel', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    """Admin for menu items."""
    list_display = ('id', 'menu', 'type', 'get_label', 'parent', 'is_active', 'sort_order')
    list_filter = ('menu', 'type', 'is_active')
    search_fields = ('translations__label', 'url')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [MenuItemTranslationInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('menu', 'parent', 'type')
        }),
        ('Link Configuration', {
            'fields': ('page', 'category_id', 'url', 'target', 'icon_class')
        }),
        ('Status', {
            'fields': ('is_active', 'sort_order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_label(self, obj):
        """Get the label from the first translation."""
        translation = obj.translations.first()
        return translation.label if translation else '-'
    get_label.short_description = 'Label'


# ============================================================================
# Sliders Admin
# ============================================================================

class SlideTranslationInline(admin.TabularInline):
    """Inline for slide translations."""
    model = SlideTranslation
    extra = 1
    fields = ('locale', 'title', 'subtitle', 'button_text')


class SlideInline(admin.TabularInline):
    """Inline for slides."""
    model = Slide
    extra = 1
    fields = ('image', 'mobile_image', 'link', 'target', 'is_active', 'sort_order', 'start_date', 'end_date')
    ordering = ('sort_order',)


@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    """Admin for sliders/carousels."""
    list_display = ('identifier', 'is_active', 'autoplay', 'autoplay_speed', 'created_at')
    list_filter = ('is_active', 'autoplay', 'loop')
    search_fields = ('identifier',)
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('channels',)
    inlines = [SlideInline]

    fieldsets = (
        ('Basic Information', {
            'fields': ('identifier', 'channels', 'is_active')
        }),
        ('Slider Settings', {
            'fields': ('autoplay', 'autoplay_speed', 'show_arrows', 'show_dots', 'loop')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Slide)
class SlideAdmin(admin.ModelAdmin):
    """Admin for individual slides."""
    list_display = ('id', 'slider', 'get_title', 'is_active', 'sort_order', 'start_date', 'end_date')
    list_filter = ('slider', 'is_active')
    search_fields = ('translations__title', 'link')
    readonly_fields = ('created_at', 'updated_at')
    date_hierarchy = 'created_at'
    inlines = [SlideTranslationInline]

    fieldsets = (
        ('Slider', {
            'fields': ('slider',)
        }),
        ('Images', {
            'fields': ('image', 'mobile_image')
        }),
        ('Link', {
            'fields': ('link', 'target')
        }),
        ('Schedule & Status', {
            'fields': ('is_active', 'sort_order', 'start_date', 'end_date')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_title(self, obj):
        """Get the title from the first translation."""
        translation = obj.translations.first()
        return translation.title if translation else '-'
    get_title.short_description = 'Title'
