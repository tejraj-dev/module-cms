"""
Signal handlers for cms module.
"""
from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
# from .models import ExampleModel


# Add your signal handlers here
# Example:
# @receiver(post_save, sender=ExampleModel)
# def example_post_save(sender, instance, created, **kwargs):
#     if created:
#         # Do something when a new instance is created
#         pass
