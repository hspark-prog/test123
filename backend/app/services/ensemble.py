from typing import List
from app.models.schemas import (
    VLMAnalysisResult,
    RecognitionResult,
    RiskLevel,
    DetectedFeature,
    PredictionResponse
)
from app.core.config import settings
from datetime import datetime


class EnsembleService:
    """Ensemble service to combine VLM and Recognition AI results"""

    def __init__(self):
        self.vlm_weight = settings.VLM_WEIGHT
        self.recognition_weight = settings.RECOGNITION_WEIGHT

    def combine_results(
        self,
        vlm_result: VLMAnalysisResult,
        recognition_result: RecognitionResult = None,
        processing_time_ms: float = 0.0,
        product_id: str = None
    ) -> PredictionResponse:
        """
        Combine VLM and Recognition AI results

        Args:
            vlm_result: VLM analysis result
            recognition_result: Recognition AI result (optional for PoC)
            processing_time_ms: Total processing time
            product_id: Product ID

        Returns:
            Final prediction response
        """
        # Calculate weighted similarity score
        if recognition_result:
            final_similarity = (
                vlm_result.similarity_score * self.vlm_weight +
                recognition_result.similarity_score * self.recognition_weight
            )
            final_confidence = (
                vlm_result.confidence * self.vlm_weight +
                recognition_result.confidence * self.recognition_weight
            )
        else:
            # Use only VLM for PoC
            final_similarity = vlm_result.similarity_score
            final_confidence = vlm_result.confidence

        # Determine final risk level based on similarity score
        final_risk_level = self._determine_risk_level(final_similarity)

        # Generate detected features
        detected_features = self._generate_detected_features(
            vlm_result,
            recognition_result
        )

        return PredictionResponse(
            product_id=product_id,
            timestamp=datetime.now(),
            risk_level=final_risk_level,
            similarity_score=round(final_similarity, 1),
            confidence=round(final_confidence, 2),
            explanation=vlm_result.explanation,
            detected_features=detected_features,
            ocr_text=vlm_result.detected_texts,
            vlm_result=vlm_result,
            recognition_result=recognition_result,
            processing_time_ms=round(processing_time_ms, 1)
        )

    def _determine_risk_level(self, similarity_score: float) -> RiskLevel:
        """
        Determine risk level based on similarity score

        Args:
            similarity_score: 0-100 similarity score

        Returns:
            RiskLevel enum
        """
        if similarity_score >= settings.HIGH_RISK_THRESHOLD:
            return RiskLevel.HIGH
        elif similarity_score >= settings.MEDIUM_RISK_THRESHOLD:
            return RiskLevel.MEDIUM
        else:
            return RiskLevel.LOW

    def _generate_detected_features(
        self,
        vlm_result: VLMAnalysisResult,
        recognition_result: RecognitionResult = None
    ) -> List[DetectedFeature]:
        """
        Generate list of detected features

        Args:
            vlm_result: VLM analysis result
            recognition_result: Recognition AI result

        Returns:
            List of DetectedFeature
        """
        features = []

        # Extract features from VLM text analysis
        explanation = vlm_result.explanation.lower()

        # Color analysis
        if any(keyword in explanation for keyword in ["색상", "빨강", "녹색", "투명", "밝은"]):
            if any(keyword in explanation for keyword in ["유사", "같은", "비슷한"]):
                features.append(DetectedFeature(
                    name="색상",
                    description="식품 유사 색상 사용",
                    is_positive=False
                ))
            else:
                features.append(DetectedFeature(
                    name="색상",
                    description="일반적인 생활용품 색상",
                    is_positive=True
                ))

        # Shape analysis
        if any(keyword in explanation for keyword in ["형태", "모양", "젤리", "캔디", "반구"]):
            if any(keyword in explanation for keyword in ["유사", "같은", "비슷한"]):
                features.append(DetectedFeature(
                    name="형태",
                    description="식품 형태와 유사함",
                    is_positive=False
                ))

        # Container analysis
        if any(keyword in explanation for keyword in ["용기", "포장", "투명"]):
            if "투명" in explanation:
                features.append(DetectedFeature(
                    name="용기",
                    description="투명 용기 (식품처럼 보임)",
                    is_positive=False
                ))

        # Warning label analysis
        if any(keyword in explanation for keyword in ["경고", "라벨", "표기"]):
            if any(keyword in explanation for keyword in ["작은", "불명확", "낮음", "부족"]):
                features.append(DetectedFeature(
                    name="라벨",
                    description="경고문구 가독성 낮음",
                    is_positive=False
                ))
            else:
                features.append(DetectedFeature(
                    name="라벨",
                    description="경고문구 명확함",
                    is_positive=True
                ))

        # OCR text analysis
        if vlm_result.detected_texts:
            toxic_keywords = ["독성", "위험", "삼키지", "섭취금지", "주의"]
            if any(keyword in text for text in vlm_result.detected_texts for keyword in toxic_keywords):
                features.append(DetectedFeature(
                    name="문자",
                    description=f"경고 텍스트 감지: {', '.join(vlm_result.detected_texts[:3])}",
                    is_positive=True
                ))

        # Add recognition AI features if available
        if recognition_result and recognition_result.detected_features:
            for feature in recognition_result.detected_features:
                features.append(DetectedFeature(
                    name="객체 감지",
                    description=feature,
                    is_positive=False
                ))

        return features
