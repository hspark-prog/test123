from fastapi import APIRouter, UploadFile, File, HTTPException, Form
from typing import Optional
import time
from app.models.schemas import PredictionResponse, HealthCheckResponse
from app.services.image_processor import ImageProcessor
from app.services.vlm_service import VLMService
from app.services.ensemble import EnsembleService
from app.core.config import settings
from datetime import datetime

router = APIRouter()

# Initialize services
image_processor = ImageProcessor(target_size=settings.TARGET_IMAGE_SIZE)
vlm_service = VLMService()
ensemble_service = EnsembleService()


@router.post("/predict", response_model=PredictionResponse)
async def predict_product_risk(
    image: UploadFile = File(...),
    product_id: Optional[str] = Form(None),
    product_name: Optional[str] = Form(None),
    manufacturer: Optional[str] = Form(None),
    category: Optional[str] = Form(None)
):
    """
    Analyze product image and predict food misidentification risk

    Args:
        image: Product image file
        product_id: Optional product ID
        product_name: Optional product name
        manufacturer: Optional manufacturer name
        category: Optional product category

    Returns:
        PredictionResponse with risk assessment
    """
    start_time = time.time()

    try:
        # Read image bytes
        image_bytes = await image.read()

        # Validate image
        if not image_processor.validate_image(image_bytes, settings.MAX_IMAGE_SIZE):
            raise HTTPException(
                status_code=400,
                detail="Invalid image. Please upload a JPG or PNG file under 5MB."
            )

        # Step 1: Preprocess image
        processed_image, base64_image = image_processor.preprocess_image(image_bytes)

        # Step 2: VLM analysis
        vlm_result = vlm_service.analyze_product(base64_image)

        # Step 3: Recognition AI (optional for PoC - currently not implemented)
        recognition_result = None
        # TODO: Implement Recognition AI service
        # recognition_result = recognition_service.analyze(processed_image)

        # Step 4: Ensemble and final judgment
        processing_time_ms = (time.time() - start_time) * 1000
        final_result = ensemble_service.combine_results(
            vlm_result=vlm_result,
            recognition_result=recognition_result,
            processing_time_ms=processing_time_ms,
            product_id=product_id or f"PROD_{int(time.time())}"
        )

        return final_result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"분석 중 오류가 발생했습니다: {str(e)}"
        )


@router.get("/health", response_model=HealthCheckResponse)
async def health_check():
    """
    Health check endpoint

    Returns:
        HealthCheckResponse with system status
    """
    return HealthCheckResponse(
        status="healthy",
        version=settings.VERSION,
        timestamp=datetime.now(),
        vlm_service="claude" if settings.USE_ANTHROPIC else "openai",
        cache_enabled=settings.CACHE_ENABLED
    )
