# Day-3

Lead form (static frontend) that posts a name and email to a FastAPI backend. The backend inserts the row into a Supabase `leads` table.
Deployed Public URL: https://day-3-frontend-six.vercel.app/

## Setup

1. Copy the env template and fill in your Supabase project values:

```powershell
copy backend\.env.example backend\.env
```

| Variable | Value |
|---|---|
| `SUPABASE_URL` | Project URL from the Supabase dashboard |
| `SUPABASE_PUBLISHABLE_KEY` | Publishable (anon) key |
| `FRONTEND_URL` | Origin you open the form from, for example `http://127.0.0.1:8080` |

The publishable key signs in as the `anon` role. In the Supabase SQL editor, allow that role to insert a lead and read the new row back:

```sql
grant select, insert on table public.leads to anon;

alter table public.leads enable row level security;

create policy "anon can insert leads"
on public.leads
for insert
to anon
with check (true);

create policy "anon can read leads"
on public.leads
for select
to anon
using (true);
```

If `id` is a serial or identity column and Postgres complains about the sequence, also grant usage on that sequence (the name is often `leads_id_seq`).

## Run with Docker

From the project root, with Docker running:

```powershell
docker compose up --build
```

- Form: http://127.0.0.1:8080
- API: http://127.0.0.1:8000

Open the form at `http://127.0.0.1:8080`. Compose sets `FRONTEND_URL` to that origin. `http://localhost:8080` is a different origin, and the API will reject it.

Stop the stack with `Ctrl+C`, then `docker compose down`.

## Run locally

Backend, from `backend`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

The API listens on http://127.0.0.1:8000. Set `FRONTEND_URL` in `backend/.env` to the exact origin you use for the form, then restart Uvicorn if it is already running.

Frontend, from `frontend` in a second terminal:

```powershell
python -m http.server 8080
```

Open http://127.0.0.1:8080 and submit the form. The page posts to `http://127.0.0.1:8000/api/leads`.

