"""
GraphQL schema for CMS module.
"""
import graphene
from .queries import Query
from .mutations import Mutation


# Export Query and Mutation for main schema
__all__ = ['Query', 'Mutation', 'schema']


schema = graphene.Schema(query=Query, mutation=Mutation)
