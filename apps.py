"""
Cms module app configuration.
"""
from django.apps import AppConfig


class CmsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'modules.cms'
    verbose_name = 'Cms'

    def ready(self):
        """
        Import signals when the app is ready.
        """
        import modules.cms.signals
