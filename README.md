# KALDASN — Backend

FastAPI backend for the KALDASN 3D printing e-commerce platform.  
Handles products, orders, and prototype requests. Talks to SQLite in development and PostgreSQL (Supabase) in production.

---

## Tech stack

| Layer | Library |
|---|---|
| API framework | FastAPI |
| ORM | SQLAlchemy 2 |
| Validation | Pydantic v2 |
| Server | Uvicorn |
| Database (dev) | SQLite (file on disk, zero setup) |
| Database (prod) | PostgreSQL — Supabase free tier |
| File uploads | Local disk (dev) → Cloudflare R2 (prod) |

---

## Repo structure

```
kaldasn-backend/
│
├── app/
│   ├── main.py          # FastAPI app — CORS, routers, startup
│   ├── config.py        # Settings loaded from .env
│   ├── database.py      # SQLAlchemy engine + session + get_db()
│   │
│   ├── models/          # SQLAlchemy table definitions
│   │   ├── product.py   # products table
│   │   ├── order.py     # orders + order_items tables
│   │   └── prototype.py # prototype_requests table
│   │
│   ├── schemas/         # Pydantic request / response models
│   │   ├── product.py
│   │   ├── order.py
│   │   └── prototype.py
│   │
│   ├── routers/         # Route handlers (one file per resource)
│   │   ├── products.py
│   │   ├── orders.py
│   │   └── prototypes.py
│   │
│   └── services/        # Business logic (empty — ready for future use)
│
├── seed.py              # One-time script to populate the DB with 12 products
├── requirements.txt     # Python dependencies
├── .env.example         # Copy this to .env and fill in values
├── .gitignore
└── README.md
```

---

## Local setup

**Prerequisites:** Python 3.11 or later.

```bash
# 1. Clone the repo
git clone https://github.com/borubhadrayaswanth25-maker/kaldasn-backend.git
cd kaldasn-backend

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your .env file
cp .env.example .env
# No changes needed for local dev — SQLite is used by default

# 5. Seed the database with the 12 catalogue products
python seed.py

# 6. Start the server
uvicorn app.main:app --reload
```

The API is now running at **http://localhost:8000**  
Interactive Swagger docs: **http://localhost:8000/docs**

> **Note:** The first time `uvicorn` starts, it automatically creates `kaldasn.db`
> and all tables. You only need to run `seed.py` once. If you change a model and
> delete `kaldasn.db`, run `seed.py` again, then restart the server.

---

## Environment variables

| Variable | Default | Description |
|---|---|---|
| `DATABASE_URL` | `sqlite:///./kaldasn.db` | SQLite for dev, Postgres URL for prod |
| `SECRET_KEY` | `dev-secret-key-…` | Change to a random string in production |
| `UPLOAD_DIR` | `uploads` | Local folder where uploaded files are stored |
| `CORS_ORIGINS` | `["http://localhost:5173"]` | Frontend origins allowed by CORS |

---

## API routes

### Products
| Method | Path | What it does |
|---|---|---|
| `GET` | `/api/v1/products/` | List all products |
| `GET` | `/api/v1/products/{id}` | Get one product |
| `POST` | `/api/v1/products/` | Create a product |
| `PATCH` | `/api/v1/products/{id}` | Update a product |
| `DELETE` | `/api/v1/products/{id}` | Delete a product |

### Orders
| Method | Path | What it does |
|---|---|---|
| `POST` | `/api/v1/orders/` | Place an order |
| `GET` | `/api/v1/orders/{id}` | Get order by ID |
| `GET` | `/api/v1/orders/` | List all orders |

### Prototype requests
| Method | Path | What it does |
|---|---|---|
| `POST` | `/api/v1/prototypes/` | Submit a prototype request (multipart, accepts photos) |
| `GET` | `/api/v1/prototypes/{id}` | Get a prototype request by ID |

---

## Switching to PostgreSQL for production

Change `DATABASE_URL` in `.env` to your Supabase connection string:

```
DATABASE_URL=postgresql://user:password@db.xxxxx.supabase.co:5432/postgres
```

That is the only change required. All models, queries, and migrations work identically against Postgres.

---

## Running after a model change

If you add or change columns in `app/models/`:

```bash
# Delete the local SQLite file so the schema is rebuilt from scratch
rm kaldasn.db

# Re-seed
python seed.py

# Restart the server
uvicorn app.main:app --reload
```

> In production you would use Alembic migrations instead of deleting the DB.
