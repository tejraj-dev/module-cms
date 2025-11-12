"""
GraphQL mutations for CMS module.
"""
import graphene
from .types import PageType, BlockType, MenuType, SliderType
from modules.cms.models import Page, Block, Menu, Slider


class CreatePage(graphene.Mutation):
    """Create a new CMS page."""
    class Arguments:
        url_key = graphene.String(required=True)
        template = graphene.String()
        status = graphene.String()
        is_homepage = graphene.Boolean()
        channel_id = graphene.Int(required=True)

    page = graphene.Field(PageType)

    def mutate(self, info, url_key, channel_id, template='default', status='draft', is_homepage=False):
        page = Page.objects.create(
            url_key=url_key,
            template=template,
            status=status,
            is_homepage=is_homepage,
            channel_id=channel_id,
            created_by=info.context.user if info.context.user.is_authenticated else None
        )
        return CreatePage(page=page)


class UpdatePage(graphene.Mutation):
    """Update an existing page."""
    class Arguments:
        id = graphene.Int(required=True)
        url_key = graphene.String()
        template = graphene.String()
        status = graphene.String()
        is_homepage = graphene.Boolean()

    page = graphene.Field(PageType)

    def mutate(self, info, id, **kwargs):
        try:
            page = Page.objects.get(pk=id)
            for key, value in kwargs.items():
                if value is not None:
                    setattr(page, key, value)
            page.save()
            return UpdatePage(page=page)
        except Page.DoesNotExist:
            return None


class DeletePage(graphene.Mutation):
    """Delete a page."""
    class Arguments:
        id = graphene.Int(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        try:
            page = Page.objects.get(pk=id)
            page.delete()
            return DeletePage(success=True)
        except Page.DoesNotExist:
            return DeletePage(success=False)


class CreateBlock(graphene.Mutation):
    """Create a new content block."""
    class Arguments:
        identifier = graphene.String(required=True)
        type = graphene.String()
        is_active = graphene.Boolean()

    block = graphene.Field(BlockType)

    def mutate(self, info, identifier, type='html', is_active=True):
        block = Block.objects.create(
            identifier=identifier,
            type=type,
            is_active=is_active
        )
        return CreateBlock(block=block)


class UpdateBlock(graphene.Mutation):
    """Update an existing block."""
    class Arguments:
        id = graphene.Int(required=True)
        identifier = graphene.String()
        type = graphene.String()
        is_active = graphene.Boolean()

    block = graphene.Field(BlockType)

    def mutate(self, info, id, **kwargs):
        try:
            block = Block.objects.get(pk=id)
            for key, value in kwargs.items():
                if value is not None:
                    setattr(block, key, value)
            block.save()
            return UpdateBlock(block=block)
        except Block.DoesNotExist:
            return None


class DeleteBlock(graphene.Mutation):
    """Delete a block."""
    class Arguments:
        id = graphene.Int(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        try:
            block = Block.objects.get(pk=id)
            block.delete()
            return DeleteBlock(success=True)
        except Block.DoesNotExist:
            return DeleteBlock(success=False)


class Mutation(graphene.ObjectType):
    """GraphQL mutations for CMS module."""
    
    create_page = CreatePage.Field()
    update_page = UpdatePage.Field()
    delete_page = DeletePage.Field()
    
    create_block = CreateBlock.Field()
    update_block = UpdateBlock.Field()
    delete_block = DeleteBlock.Field()
