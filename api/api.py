import strawberry
from strawberry.fastapi import GraphQLRouter

from .query import Query

schema = strawberry.Schema(Query)
graphql_router = GraphQLRouter(schema)