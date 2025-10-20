import strawberry

def helloWorld():
    return "hello world"

@strawberry.type
class Query:
    @strawberry.field
    def helloWorld() -> str:
        return "hello world"