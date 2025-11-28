from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum


class RiskLevel(str, Enum):
    """Risk level enumeration"""
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class DetectedFeature(BaseModel):
    """Detected feature in the product"""
    name: str
    description: str
    is_positive: bool = False  # True if feature reduces risk


class AnalysisStage(str, Enum):
    """Analysis processing stages"""
    PREPROCESSING = "이미지 전처리 중..."
    VLM_ANALYSIS = "VLM 분석 중..."
    RISK_ASSESSMENT = "위험도 판정 중..."
    COMPLETED = "분석 완료"


class PredictionRequest(BaseModel):
    """Request model for prediction endpoint"""
    product_id: Optional[str] = None
    product_name: Optional[str] = None
    manufacturer: Optional[str] = None
    category: Optional[str] = None


class VLMAnalysisResult(BaseModel):
    """VLM analysis result"""
    risk_level: RiskLevel
    similarity_score: float = Field(..., ge=0, le=100)
    explanation: str
    confidence: float = Field(..., ge=0, le=1)
    detected_texts: List[str] = []


class RecognitionResult(BaseModel):
    """Recognition AI result"""
    risk_level: RiskLevel
    similarity_score: float = Field(..., ge=0, le=100)
    confidence: float = Field(..., ge=0, le=1)
    detected_features: List[str] = []


class DetailedAnalysis(BaseModel):
    """Detailed analysis breakdown"""
    visual_similarity: dict
    ocr_analysis: dict
    label_analysis: dict
    model_judgments: dict
    recommendations: List[str]
    similar_cases: List[dict] = []


class PredictionResponse(BaseModel):
    """Response model for prediction endpoint"""
    # Basic Info
    product_id: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)

    # Risk Assessment
    risk_level: RiskLevel
    similarity_score: float = Field(..., ge=0, le=100)
    confidence: float = Field(..., ge=0, le=1)

    # Analysis Results
    explanation: str
    detected_features: List[DetectedFeature]
    ocr_text: List[str] = []

    # Model Details
    vlm_result: Optional[VLMAnalysisResult] = None
    recognition_result: Optional[RecognitionResult] = None

    # Processing Info
    processing_time_ms: Optional[float] = None

    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "CHEM20251001001",
                "timestamp": "2025-11-28T14:32:00Z",
                "risk_level": "HIGH",
                "similarity_score": 82.0,
                "confidence": 0.92,
                "explanation": "이 제품은 수박 모양의 젤리형 생활화학제품입니다...",
                "detected_features": [
                    {
                        "name": "색상",
                        "description": "수박 유사 (빨강/녹색 투톤)",
                        "is_positive": False
                    }
                ],
                "ocr_text": ["독성", "삼키지 말 것"],
                "processing_time_ms": 2850.5
            }
        }


class HistoryItem(BaseModel):
    """Analysis history item"""
    id: str
    product_name: Optional[str]
    risk_level: RiskLevel
    similarity_score: float
    timestamp: datetime
    thumbnail_url: Optional[str] = None


class DashboardStats(BaseModel):
    """Dashboard statistics"""
    total_analyzed: int
    high_risk_count: int
    medium_risk_count: int
    low_risk_count: int
    today_analyzed: int
    monthly_analyzed: int
    accuracy_rate: float
    avg_processing_time: float
    system_uptime: float


class HealthCheckResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    timestamp: datetime
    vlm_service: str
    cache_enabled: bool
