"""
CMS models for content management.
Includes pages, blocks, menus, and sliders with multi-language support.
"""
from django.db import models
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _
from modules.core.models import Channel, Locale

User = get_user_model()


# ============================================================================
# Pages
# ============================================================================

class Page(models.Model):
    """CMS Pages for creating static and dynamic content."""

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]

    TEMPLATE_CHOICES = [
        ('default', 'Default Template'),
        ('full-width', 'Full Width'),
        ('sidebar-left', 'Sidebar Left'),
        ('sidebar-right', 'Sidebar Right'),
        ('landing', 'Landing Page'),
        ('contact', 'Contact Page'),
    ]

    url_key = models.CharField(max_length=255, unique=True, db_index=True, help_text="URL slug for the page")
    template = models.CharField(max_length=255, choices=TEMPLATE_CHOICES, default='default')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='draft')
    is_homepage = models.BooleanField(default=False, help_text="Set as homepage")
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='pages')
    layout = models.TextField(null=True, blank=True, help_text="Custom layout JSON")
    custom_css = models.TextField(null=True, blank=True, help_text="Custom CSS for this page")
    custom_js = models.TextField(null=True, blank=True, help_text="Custom JavaScript for this page")
    published_at = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='cms_pages_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cms_pages'
        verbose_name = _('CMS Page')
        verbose_name_plural = _('CMS Pages')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['url_key']),
            models.Index(fields=['status']),
            models.Index(fields=['channel']),
        ]

    def __str__(self):
        return f"{self.url_key} ({self.get_status_display()})"


class PageTranslation(models.Model):
    """Translations for CMS pages."""
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='translations')
    locale = models.ForeignKey(Locale, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    content = models.TextField(help_text="Main page content (HTML supported)")
    meta_title = models.CharField(max_length=255, null=True, blank=True)
    meta_description = models.TextField(null=True, blank=True)
    meta_keywords = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'cms_page_translations'
        unique_together = [['page', 'locale']]
        verbose_name = _('Page Translation')
        verbose_name_plural = _('Page Translations')

    def __str__(self):
        return f"{self.title} ({self.locale.code})"


# ============================================================================
# Content Blocks
# ============================================================================

class Block(models.Model):
    """Reusable content blocks that can be placed anywhere on the site."""

    TYPE_CHOICES = [
        ('text', 'Text Block'),
        ('html', 'HTML Block'),
        ('image', 'Image Block'),
        ('video', 'Video Block'),
        ('banner', 'Banner'),
        ('feature', 'Feature Block'),
        ('testimonial', 'Testimonial'),
        ('faq', 'FAQ Block'),
        ('custom', 'Custom Block'),
    ]

    identifier = models.CharField(max_length=255, unique=True, db_index=True, help_text="Unique identifier for programmatic access")
    type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='html')
    channels = models.ManyToManyField(Channel, related_name='blocks', blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.IntegerField(default=0)
    custom_css = models.TextField(null=True, blank=True)
    custom_js = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cms_blocks'
        verbose_name = _('CMS Block')
        verbose_name_plural = _('CMS Blocks')
        ordering = ['sort_order', 'identifier']
        indexes = [
            models.Index(fields=['identifier']),
            models.Index(fields=['type']),
        ]

    def __str__(self):
        return f"{self.identifier} ({self.get_type_display()})"


class BlockTranslation(models.Model):
    """Translations for content blocks."""
    block = models.ForeignKey(Block, on_delete=models.CASCADE, related_name='translations')
    locale = models.ForeignKey(Locale, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    content = models.TextField(help_text="Block content (HTML supported)")
    link = models.CharField(max_length=255, null=True, blank=True, help_text="Optional link URL")
    link_text = models.CharField(max_length=100, null=True, blank=True, help_text="Link button text")

    class Meta:
        db_table = 'cms_block_translations'
        unique_together = [['block', 'locale']]
        verbose_name = _('Block Translation')
        verbose_name_plural = _('Block Translations')

    def __str__(self):
        return f"{self.title} ({self.locale.code})"


# ============================================================================
# Navigation Menus
# ============================================================================

class Menu(models.Model):
    """Navigation menus for the site."""

    POSITION_CHOICES = [
        ('header', 'Header'),
        ('footer', 'Footer'),
        ('sidebar', 'Sidebar'),
        ('mobile', 'Mobile'),
        ('custom', 'Custom'),
    ]

    identifier = models.CharField(max_length=255, unique=True, db_index=True)
    position = models.CharField(max_length=50, choices=POSITION_CHOICES, default='header')
    channel = models.ForeignKey(Channel, on_delete=models.CASCADE, related_name='menus')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cms_menus'
        verbose_name = _('Menu')
        verbose_name_plural = _('Menus')
        ordering = ['position', 'identifier']
        indexes = [
            models.Index(fields=['identifier']),
            models.Index(fields=['position']),
        ]

    def __str__(self):
        return f"{self.identifier} ({self.get_position_display()})"


class MenuItem(models.Model):
    """Menu items with hierarchical structure."""

    TYPE_CHOICES = [
        ('page', 'CMS Page'),
        ('category', 'Product Category'),
        ('url', 'Custom URL'),
        ('separator', 'Separator'),
    ]

    menu = models.ForeignKey(Menu, on_delete=models.CASCADE, related_name='items')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    type = models.CharField(max_length=50, choices=TYPE_CHOICES, default='url')
    page = models.ForeignKey(Page, on_delete=models.CASCADE, null=True, blank=True, related_name='menu_items')
    category_id = models.IntegerField(null=True, blank=True, help_text="Product category ID")
    url = models.CharField(max_length=500, null=True, blank=True, help_text="Custom URL")
    target = models.CharField(max_length=20, default='_self', help_text="Link target (_self, _blank, etc.)")
    icon_class = models.CharField(max_length=100, null=True, blank=True, help_text="CSS icon class")
    is_active = models.BooleanField(default=True)
    sort_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cms_menu_items'
        verbose_name = _('Menu Item')
        verbose_name_plural = _('Menu Items')
        ordering = ['menu', 'sort_order']
        indexes = [
            models.Index(fields=['menu', 'sort_order']),
            models.Index(fields=['parent']),
        ]

    def __str__(self):
        return f"MenuItem {self.id} - {self.type}"


class MenuItemTranslation(models.Model):
    """Translations for menu items."""
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='translations')
    locale = models.ForeignKey(Locale, on_delete=models.CASCADE)
    label = models.CharField(max_length=255, help_text="Display text for menu item")
    description = models.TextField(null=True, blank=True, help_text="Optional description/tooltip")

    class Meta:
        db_table = 'cms_menu_item_translations'
        unique_together = [['menu_item', 'locale']]
        verbose_name = _('Menu Item Translation')
        verbose_name_plural = _('Menu Item Translations')

    def __str__(self):
        return f"{self.label} ({self.locale.code})"


# ============================================================================
# Sliders / Carousels
# ============================================================================

class Slider(models.Model):
    """Sliders/carousels for promotional content."""

    identifier = models.CharField(max_length=255, unique=True, db_index=True)
    channels = models.ManyToManyField(Channel, related_name='sliders', blank=True)
    is_active = models.BooleanField(default=True)
    autoplay = models.BooleanField(default=True)
    autoplay_speed = models.IntegerField(default=5000, help_text="Autoplay speed in milliseconds")
    show_arrows = models.BooleanField(default=True)
    show_dots = models.BooleanField(default=True)
    loop = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cms_sliders'
        verbose_name = _('Slider')
        verbose_name_plural = _('Sliders')
        ordering = ['identifier']
        indexes = [
            models.Index(fields=['identifier']),
        ]

    def __str__(self):
        return self.identifier


class Slide(models.Model):
    """Individual slides within a slider."""

    slider = models.ForeignKey(Slider, on_delete=models.CASCADE, related_name='slides')
    image = models.CharField(max_length=500, help_text="Image URL or path")
    mobile_image = models.CharField(max_length=500, null=True, blank=True, help_text="Optional mobile-specific image")
    link = models.CharField(max_length=500, null=True, blank=True, help_text="Optional link URL")
    target = models.CharField(max_length=20, default='_self')
    is_active = models.BooleanField(default=True)
    sort_order = models.IntegerField(default=0)
    start_date = models.DateTimeField(null=True, blank=True, help_text="When to start showing this slide")
    end_date = models.DateTimeField(null=True, blank=True, help_text="When to stop showing this slide")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cms_slides'
        verbose_name = _('Slide')
        verbose_name_plural = _('Slides')
        ordering = ['slider', 'sort_order']
        indexes = [
            models.Index(fields=['slider', 'sort_order']),
        ]

    def __str__(self):
        return f"Slide {self.id} - {self.slider.identifier}"


class SlideTranslation(models.Model):
    """Translations for slides."""
    slide = models.ForeignKey(Slide, on_delete=models.CASCADE, related_name='translations')
    locale = models.ForeignKey(Locale, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, null=True, blank=True)
    subtitle = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    button_text = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = 'cms_slide_translations'
        unique_together = [['slide', 'locale']]
        verbose_name = _('Slide Translation')
        verbose_name_plural = _('Slide Translations')

    def __str__(self):
        return f"{self.title or 'Slide'} ({self.locale.code})"
