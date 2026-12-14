from fastapi import FastAPI

from app.routers import contacts

app = FastAPI(
    title="Contact Book API",
    description="Contacts with Pydantic validation",
    version="0.1.0",
)

app.include_router(contacts.router)


@app.get("/")
def root():
    return {"app": "Contact Book API", "docs": "/docs"}
