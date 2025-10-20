from fastapi import FastAPI

from db.db import connect_to_db
from api.api import graphql_router

app = FastAPI()

app.include_router(graphql_router, prefix="/graphql")

cursor = connect_to_db("SELECT version()")