from fastapi import APIRouter
from controllers.user_controller import health_check, validate_lead, get_lead
user_router = APIRouter(prefix="/api", tags=["Sample Router"])

user_router.add_api_route(path="/health", endpoint=health_check, status_code=200)

user_router.add_api_route(path="/leads", endpoint=validate_lead, status_code=201, methods=["POST"])

user_router.add_api_route(path="/get-lead", endpoint=get_lead, status_code=200, methods=["POST"])