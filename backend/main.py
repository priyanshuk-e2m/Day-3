from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.user_router import user_router
from dotenv import load_dotenv
from os import getenv
from lifespan import lifespan
load_dotenv()

app = FastAPI(title="Day-3 Block-4", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[getenv("FRONTEND_URL")],
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)

app.include_router(user_router)
