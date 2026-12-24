from supabase import acreate_client
from os import getenv
from fastapi import Request

async def create_supabase_client():
    client = await acreate_client(
        supabase_url= getenv("SUPABASE_URL"),
        supabase_key= getenv("SUPABASE_PUBLISHABLE_KEY")
    )
    return client

def get_client(request: Request):
    return request.app.state.supabase_client