# Government Complaint System Backend

FastAPI backend with PostgreSQL, SQLAlchemy, Alembic, JWT auth, custom login (email + phone + password), and Google OAuth 2.0 login.

## Project structure

```
.
├── alembic
│   ├── env.py
│   ├── script.py.mako
│   └── versions
│       └── 0001_initial_schema.py
├── alembic.ini
├── app
│   ├── api
│   │   ├── router.py
│   │   └── routes
│   │       ├── auth.py
│   │       ├── complaints.py
│   │       └── users.py
│   ├── core
│   │   ├── config.py
│   │   ├── deps.py
│   │   └── security.py
│   ├── db
│   │   ├── base.py
│   │   └── session.py
│   ├── models
│   │   ├── complaint.py
│   │   └── user.py
│   ├── schemas
│   │   ├── auth.py
│   │   ├── complaint.py
│   │   └── user.py
│   └── main.py
├── requirements.txt
└── .env.example
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create `.env` from `.env.example` and update values.
4. Run migrations:

```bash
alembic upgrade head
```

5. Start the server:

```bash
uvicorn app.main:app --reload
```

## API endpoints

- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/oauth/google`
- `GET /users/me`
- `POST /complaints`
- `GET /complaints`
- `GET /complaints/{id}`

All user and complaint endpoints are JWT-protected except registration/login/oauth routes.

## Admin account policy

There is no admin signup API. Create admin users manually in DB by setting:

- `role = 'ADMIN'`
- `is_active = true`

Example SQL:

```sql
UPDATE users SET role = 'ADMIN' WHERE email = 'admin@example.gov';
```
