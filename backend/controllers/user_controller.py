from models.user_model import LeadRequest, GetLeadRequest
from clients.supabase_client import get_client
from fastapi import Request

def health_check():
    return {"status": "ok"}


async def validate_lead(request: LeadRequest, fastapi_req: Request):
    client = get_client(fastapi_req)
    response = await client.table("leads").insert({"name": request.name, "email": request.email}).execute()
    return response.data[0]


async def get_lead(request: GetLeadRequest, fastapi_req: Request):
    client = get_client(fastapi_req)
    response = await client.table("leads").select().eq("id", request.id).execute()
    return response.data[0]