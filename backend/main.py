from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
import uvicorn
from contextlib import asynccontextmanager

from .database import engine, Base, get_db
from .routers import prospects, outreach

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (only for MVP/dev. Real app uses Alembic)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Cleanup on shutdown
    await engine.dispose()

app = FastAPI(
    title="LeadMap Pro 2.0 API",
    description="Backend services for LeadMap Pro CRM and Enrichment",
    version="2.0.0",
    lifespan=lifespan
)

# CORS config to allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*", "X-Canvas-Fingerprint"],
)

# Root endpoint
@app.get("/health", tags=["System"])
async def health_check():
    return {"status": "healthy", "version": "2.0.0"}

# Include Routers
app.include_router(prospects.router)
app.include_router(outreach.router)

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
