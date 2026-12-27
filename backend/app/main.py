from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database import engine
from app.models import Base

from app.api.violations import router as violation_router
from app.api.auth import router as auth_router
from app.api.analytics import router as analytics_router
from app.api.system import router as system_router  # ✅ import only

# Create database tables
Base.metadata.create_all(bind=engine)

# ✅ CREATE APP FIRST
app = FastAPI(title="PPE Workplace Safety")

# CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static folder for violation images
app.mount("/violations", StaticFiles(directory="violations"), name="violations")

# ✅ REGISTER ROUTERS AFTER app is created
app.include_router(auth_router)
app.include_router(violation_router)
app.include_router(analytics_router)
app.include_router(system_router)