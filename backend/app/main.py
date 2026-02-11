"""
HealthClear Platform - Main FastAPI Application
Patient-Centric Healthcare Cost & Treatment Rating Platform
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse
import uvicorn

from app.config import settings

# Create FastAPI application
app = FastAPI(
    title="HealthClear API",
    description="Patient-Centric Healthcare Cost & Treatment Rating Platform with BIS Compliance",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# CORS Middleware - Allow all origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=["*"],
    expose_headers=["*"],
    max_age=3600,
)

# GZip Compression
app.add_middleware(GZipMiddleware, minimum_size=1000)


@app.get("/")
async def root():
    """Root endpoint - API health check"""
    return {
        "message": "HealthClear API",
        "version": "1.0.0",
        "status": "operational",
        "features": [
            "Cost Estimation",
            "Provider Directory",
            "Treatment Ratings",
            "AI-Powered Navigation (Grok)",
            "Bill Verification (BIS IS 19493:2025 Compliant)"
        ]
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT
    }


# API Routes
from app.api import bills, cost, providers, ai, symptom_analysis, bill_summarization, schemes

app.include_router(bills.router, prefix="/api/bills", tags=["Bill Verification 🏆"])
app.include_router(cost.router, prefix="/api/cost", tags=["Cost Estimation"])
app.include_router(providers.router, prefix="/api/providers", tags=["Provider Directory"])
app.include_router(ai.router, prefix="/api/ai", tags=["AI Assistant 🤖"])
app.include_router(symptom_analysis.router)  # Already has /api/ai prefix
app.include_router(bill_summarization.router)  # Already has /api/ai prefix
app.include_router(schemes.router)  # Has /api/schemes prefix

# Additional routers will be added as they're implemented
# from app.api import ratings, users, appointments
# app.include_router(ratings.router, prefix="/api/ratings", tags=["Ratings"])
# app.include_router(users.router, prefix="/api/users", tags=["Users"])
# app.include_router(appointments.router, prefix="/api/appointments", tags=["Appointments"])



if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True if settings.ENVIRONMENT == "development" else False
    )
