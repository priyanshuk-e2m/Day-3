from contextlib import asynccontextmanager
from clients.supabase_client import create_supabase_client
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = await create_supabase_client()
    app.state.supabase_client = client

    yield

    if client._postgrest is not None:
        await client._postgrest.aclose()
    await client.auth.close()