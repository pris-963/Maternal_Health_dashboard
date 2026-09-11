from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.countries import router as countries_router
from routes.analytics import router as analytics_router
from routes.predictions import router as predictions_router

from database.mongodb import (
    database_health
)


# ============================================================
# CREATE FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="Maternal Health SDG 3.1 API",
    description=(
        "API for analyzing maternal mortality, "
        "SDG 3.1 progress, trends, rankings, "
        "and MMR predictions."
    ),
    version="1.0.0"
)


# ============================================================
# CORS CONFIGURATION
# ============================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=[
        "*"
    ],

    allow_headers=[
        "*"
    ]
)


# ============================================================
# INCLUDE ROUTERS
# ============================================================

app.include_router(
    countries_router
)

app.include_router(
    analytics_router
)

app.include_router(
    predictions_router
)


# ============================================================
# ROOT ENDPOINT
# ============================================================

@app.get("/")
def root():
    """
    Root API endpoint.
    """

    return {
        "success": True,
        "message": (
            "Maternal Health SDG 3.1 API "
            "is running."
        ),
        "version": "1.0.0"
    }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health():
    """
    Check backend and database status.
    """

    try:

        db_status = database_health()

    except Exception as error:

        db_status = {
            "status": "error",
            "message": str(error)
        }

    return {
        "success": True,
        "backend": "running",
        "database": db_status
    }


# ============================================================
# API INFORMATION
# ============================================================

@app.get("/api")
def api_information():
    """
    Display available API sections.
    """

    return {
        "success": True,

        "name": (
            "Maternal Health SDG 3.1 API"
        ),

        "endpoints": {

            "countries":
                "/api/countries/",

            "country_details":
                "/api/countries/{country}",

            "country_trend":
                "/api/countries/{country}/trend",

            "country_sdg":
                "/api/countries/{country}/sdg-progress",

            "overview":
                "/api/analytics/overview",

            "trends":
                "/api/analytics/trends",

            "correlation":
                "/api/analytics/correlation",

            "rankings":
                "/api/analytics/rankings",

            "sdg_progress":
                "/api/analytics/sdg-progress",

            "prediction":
                "/api/predictions/{country}"
        }
    }