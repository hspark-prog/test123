from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.api.endpoints import predict
import logging

# Configure logging
logging.basicConfig(level=settings.LOG_LEVEL)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="AI-powered food misidentification risk detection for household chemical products",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(
    predict.router,
    prefix=settings.API_V1_STR,
    tags=["prediction"]
)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "ChemicalGuard AI - 식품모양 생활화학제품 AI 판독 서비스",
        "version": settings.VERSION,
        "status": "운영 중",
        "docs_url": "/docs"
    }


@app.get("/api/health")
async def api_health():
    """API health check"""
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
            "service": "ChemicalGuard AI",
            "version": settings.VERSION
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
