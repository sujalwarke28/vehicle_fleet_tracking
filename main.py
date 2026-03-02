from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from schema import schema
from database import init_db

# Initialize FastAPI app
app = FastAPI(
    title="Fleet Management GraphQL API",
    description="A GraphQL API for managing vehicles, drivers, trips, and maintenance",
    version="1.0.0"
)

# Create GraphQL router with GraphiQL enabled
graphql_app = GraphQLRouter(schema, graphiql=True)

# Mount GraphQL endpoint
app.include_router(graphql_app, prefix="/graphql")


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup."""
    init_db()
    print("Database initialized!")
    print("GraphiQL UI available at: http://localhost:8000/graphql")


@app.get("/")
async def root():
    """Root endpoint with info."""
    return {
        "message": "Fleet Management GraphQL API",
        "graphql_endpoint": "/graphql",
        "graphiql_ui": "http://localhost:8000/graphql"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
