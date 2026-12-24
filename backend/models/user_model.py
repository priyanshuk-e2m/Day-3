from pydantic import BaseModel, EmailStr

class LeadRequest(BaseModel):
    name: str
    email: EmailStr


class GetLeadRequest(BaseModel):
    id: int