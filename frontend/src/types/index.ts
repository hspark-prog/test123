export type RiskLevel = 'HIGH' | 'MEDIUM' | 'LOW';

export interface DetectedFeature {
  name: string;
  description: string;
  is_positive: boolean;
}

export interface VLMAnalysisResult {
  risk_level: RiskLevel;
  similarity_score: number;
  confidence: number;
  explanation: string;
  detected_texts: string[];
}

export interface RecognitionResult {
  risk_level: RiskLevel;
  similarity_score: number;
  confidence: number;
  detected_features: string[];
}

export interface PredictionResponse {
  product_id: string;
  timestamp: string;
  risk_level: RiskLevel;
  similarity_score: number;
  confidence: number;
  explanation: string;
  detected_features: DetectedFeature[];
  ocr_text: string[];
  vlm_result?: VLMAnalysisResult;
  recognition_result?: RecognitionResult;
  processing_time_ms?: number;
}

export interface AnalysisStage {
  stage: string;
  message: string;
  progress: number;
}
