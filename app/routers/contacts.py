from datetime import datetime
from typing import Optional

from fastapi import APIRouter, HTTPException

from app.schemas.contact import Category, ContactCreate, ContactResponse, ContactUpdate

router = APIRouter(prefix="/contacts", tags=["contacts"])

# in-memory storage, resets when the server restarts
contacts_db: list[dict] = []
next_id: int = 1


@router.post("", response_model=ContactResponse, status_code=201)
def create_contact(contact: ContactCreate):
    global next_id
    new_contact = {
        "id": next_id,
        **contact.model_dump(),
        "created_at": datetime.now().isoformat(),
    }
    contacts_db.append(new_contact)
    next_id += 1
    return new_contact


@router.get("", response_model=list[ContactResponse])
def list_contacts(category: Optional[Category] = None):
    # /contacts?category=work only shows work contacts
    if category:
        return [c for c in contacts_db if c["category"] == category]
    return contacts_db


@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(contact_id: int):
    for contact in contacts_db:
        if contact["id"] == contact_id:
            return contact
    raise HTTPException(status_code=404, detail="Contact not found")


@router.patch("/{contact_id}", response_model=ContactResponse)
def update_contact(contact_id: int, updates: ContactUpdate):
    for contact in contacts_db:
        if contact["id"] == contact_id:
            # exclude_unset = only the fields the client actually sent
            contact.update(updates.model_dump(exclude_unset=True))
            return contact
    raise HTTPException(status_code=404, detail="Contact not found")
