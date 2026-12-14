# Contact Book API

Module 5 exercise: a contact book where Pydantic does the validation.

```
contact-book-api/
├── app/
│   ├── main.py              ← creates the app, includes the router
│   ├── routers/
│   │   └── contacts.py      ← the 4 endpoints
│   └── schemas/
│       └── contact.py       ← ContactCreate, ContactUpdate, ContactResponse, Category enum
└── requirements.txt
```

## Run it

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs.

| Method | Path | Does |
|---|---|---|
| POST | `/contacts` | Create a contact (201) |
| GET | `/contacts` | List contacts, or filter with `?category=work` |
| GET | `/contacts/{contact_id}` | One contact, or 404 |
| PATCH | `/contacts/{contact_id}` | Change only the fields you send |

## Validation rules

- `first_name` / `last_name`: 1-50 characters
- `email`: must have an `@` (custom validator)
- `phone`: optional, but if you send one it has to be 10-15 characters
- `category`: `personal`, `work`, or `family`

Bad data gets a 422 that says which field failed and why.
