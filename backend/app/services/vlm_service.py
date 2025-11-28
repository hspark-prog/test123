import anthropic
import openai
from typing import Dict, Any, Optional
import json
import re
from app.models.schemas import VLMAnalysisResult, RiskLevel
from app.core.config import settings


class VLMService:
    """Vision-Language Model service for product analysis"""

    def __init__(self):
        self.use_anthropic = settings.USE_ANTHROPIC

        if self.use_anthropic and settings.ANTHROPIC_API_KEY:
            self.anthropic_client = anthropic.Anthropic(
                api_key=settings.ANTHROPIC_API_KEY
            )
        elif settings.OPENAI_API_KEY:
            self.openai_client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
        else:
            raise ValueError("No API key provided for VLM service")

    def analyze_product(self, base64_image: str) -> VLMAnalysisResult:
        """
        Analyze product image using VLM

        Args:
            base64_image: Base64 encoded image

        Returns:
            VLMAnalysisResult with risk assessment
        """
        if self.use_anthropic:
            return self._analyze_with_claude(base64_image)
        else:
            return self._analyze_with_openai(base64_image)

    def _analyze_with_claude(self, base64_image: str) -> VLMAnalysisResult:
        """Analyze using Claude Vision"""

        prompt = self._get_analysis_prompt()

        try:
            response = self.anthropic_client.messages.create(
                model=settings.VLM_MODEL,
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "image",
                                "source": {
                                    "type": "base64",
                                    "media_type": "image/png",
                                    "data": base64_image,
                                },
                            },
                            {
                                "type": "text",
                                "text": prompt
                            }
                        ],
                    }
                ],
            )

            # Parse response
            result_text = response.content[0].text
            return self._parse_vlm_response(result_text)

        except Exception as e:
            raise Exception(f"Claude API error: {str(e)}")

    def _analyze_with_openai(self, base64_image: str) -> VLMAnalysisResult:
        """Analyze using OpenAI GPT-4 Vision"""

        prompt = self._get_analysis_prompt()

        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/png;base64,{base64_image}"
                                },
                            },
                        ],
                    }
                ],
                max_tokens=1024,
            )

            result_text = response.choices[0].message.content
            return self._parse_vlm_response(result_text)

        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")

    def _get_analysis_prompt(self) -> str:
        """Get VLM analysis prompt"""
        return """당신은 생활화학제품의 식품 오인 위험을 평가하는 AI 전문가입니다.

제공된 이미지를 분석하여 다음 정보를 JSON 형식으로 제공해주세요:

1. **risk_level**: "HIGH", "MEDIUM", "LOW" 중 하나
   - HIGH (70% 이상): 음식으로 오인할 확률이 매우 높음
   - MEDIUM (40-70%): 부분적으로 음식과 유사함
   - LOW (40% 미만): 명백하게 생활화학제품임

2. **similarity_score**: 0-100 사이의 식품 유사도 점수

3. **confidence**: 0-1 사이의 판정 신뢰도

4. **explanation**: 2-3 문장으로 판정 근거를 한글로 설명
   (색상, 형태, 용기, 라벨, 경고문구 등을 분석하여 설명)

5. **detected_texts**: OCR로 감지된 주요 텍스트 리스트

분석 시 다음 요소를 고려하세요:
- 색상 (식품과 유사한 밝은 색상인가?)
- 형태 (젤리, 캔디, 음료병 등 식품 형태인가?)
- 용기 (투명하거나 식품 용기처럼 보이는가?)
- 라벨 (경고문구가 명확한가? 식품 로고가 있는가?)
- 크기 및 포장 (한입 크기이거나 식품처럼 포장되어 있는가?)

응답 형식 (JSON만 반환):
{
  "risk_level": "HIGH",
  "similarity_score": 82.0,
  "confidence": 0.92,
  "explanation": "이 제품은 수박 모양의 젤리형 생활화학제품입니다. 밝은 빨강과 녹색으로 칠해진 외형이 실제 수박과 매우 유사하며, 투명한 용기에 포장되어 있어 어린이가 식품으로 오인할 확률이 매우 높습니다.",
  "detected_texts": ["독성", "삼키지 말 것", "ChemicalGel"]
}
"""

    def _parse_vlm_response(self, response_text: str) -> VLMAnalysisResult:
        """
        Parse VLM response into structured result

        Args:
            response_text: Raw VLM response

        Returns:
            VLMAnalysisResult
        """
        try:
            # Extract JSON from response (handle markdown code blocks)
            json_match = re.search(r'\{[\s\S]*\}', response_text)
            if json_match:
                json_str = json_match.group(0)
                data = json.loads(json_str)
            else:
                # Fallback: try to parse entire response
                data = json.loads(response_text)

            return VLMAnalysisResult(
                risk_level=RiskLevel(data.get("risk_level", "MEDIUM")),
                similarity_score=float(data.get("similarity_score", 50.0)),
                confidence=float(data.get("confidence", 0.5)),
                explanation=data.get("explanation", "분석 결과를 생성할 수 없습니다."),
                detected_texts=data.get("detected_texts", [])
            )

        except Exception as e:
            # Fallback result if parsing fails
            return VLMAnalysisResult(
                risk_level=RiskLevel.MEDIUM,
                similarity_score=50.0,
                confidence=0.5,
                explanation=f"VLM 응답을 파싱하는 중 오류가 발생했습니다: {str(e)}\n\n원본 응답:\n{response_text}",
                detected_texts=[]
            )
