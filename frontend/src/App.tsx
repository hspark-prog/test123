import { useState } from 'react';
import ImageUpload from './components/ImageUpload';
import AnalysisResult from './components/AnalysisResult';
import { predictProductRisk } from './services/api';
import { PredictionResponse } from './types';
import { Loader2, AlertCircle } from 'lucide-react';

function App() {
  const [selectedImage, setSelectedImage] = useState<File | null>(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState<PredictionResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [analysisStage, setAnalysisStage] = useState<string>('');

  const handleImageSelect = (file: File) => {
    setSelectedImage(file);
    setResult(null);
    setError(null);
  };

  const handleClear = () => {
    setSelectedImage(null);
    setResult(null);
    setError(null);
  };

  const handleAnalyze = async () => {
    if (!selectedImage) return;

    setIsAnalyzing(true);
    setError(null);
    setResult(null);

    try {
      // Stage 1
      setAnalysisStage('이미지 전처리 중...');
      await new Promise(resolve => setTimeout(resolve, 500));

      // Stage 2
      setAnalysisStage('VLM 분석 중...');
      await new Promise(resolve => setTimeout(resolve, 500));

      // Stage 3
      setAnalysisStage('위험도 판정 중...');

      const response = await predictProductRisk({
        image: selectedImage,
      });

      setResult(response);
      setAnalysisStage('분석 완료');
    } catch (err: any) {
      console.error('Analysis error:', err);
      setError(err.response?.data?.detail || '분석 중 오류가 발생했습니다. 다시 시도해주세요.');
    } finally {
      setIsAnalyzing(false);
      setAnalysisStage('');
    }
  };

  const handleNewAnalysis = () => {
    setSelectedImage(null);
    setResult(null);
    setError(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-gray-900">
            ChemicalGuard AI
          </h1>
          <p className="text-sm text-gray-600 mt-1">
            식품모양 생활화학제품 AI 판독 서비스
          </p>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-8">
        <div className="grid md:grid-cols-2 gap-8">
          {/* Left Panel - Image Upload */}
          <div className="space-y-4">
            <div className="card">
              <h2 className="text-xl font-semibold text-gray-800 mb-4">
                제품 이미지 업로드
              </h2>
              <p className="text-sm text-gray-600 mb-4">
                제품 이미지를 업로드하여 식품 오인 위험을 즉시 진단하세요
              </p>

              <ImageUpload
                onImageSelect={handleImageSelect}
                selectedImage={selectedImage}
                onClear={handleClear}
                disabled={isAnalyzing}
              />

              {selectedImage && !result && (
                <button
                  onClick={handleAnalyze}
                  disabled={isAnalyzing}
                  className="w-full mt-4 btn btn-primary flex items-center justify-center disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {isAnalyzing ? (
                    <>
                      <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                      {analysisStage}
                    </>
                  ) : (
                    '분석 시작'
                  )}
                </button>
              )}
            </div>

            {/* Info Card */}
            <div className="card bg-blue-50 border border-blue-200">
              <h3 className="font-semibold text-blue-900 mb-2">분석 기준</h3>
              <ul className="text-sm text-blue-800 space-y-1">
                <li>• 색상: 식품과 유사한 밝은 색상</li>
                <li>• 형태: 젤리, 캔디, 음료병 등 식품 형태</li>
                <li>• 용기: 투명하거나 식품 용기처럼 보이는 포장</li>
                <li>• 라벨: 경고문구의 명확성</li>
                <li>• 크기: 한입 크기이거나 식품처럼 포장</li>
              </ul>
            </div>
          </div>

          {/* Right Panel - Results */}
          <div>
            {error && (
              <div className="card bg-red-50 border border-red-200">
                <div className="flex items-start space-x-3">
                  <AlertCircle className="w-5 h-5 text-red-600 flex-shrink-0 mt-0.5" />
                  <div>
                    <h3 className="font-semibold text-red-900">오류 발생</h3>
                    <p className="text-sm text-red-700 mt-1">{error}</p>
                  </div>
                </div>
              </div>
            )}

            {result && (
              <AnalysisResult
                result={result}
                onNewAnalysis={handleNewAnalysis}
              />
            )}

            {!result && !error && !isAnalyzing && (
              <div className="card text-center py-12">
                <div className="text-gray-400 mb-4">
                  <svg
                    className="w-24 h-24 mx-auto"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                    />
                  </svg>
                </div>
                <p className="text-gray-500">
                  이미지를 업로드하고 분석을 시작하세요
                </p>
              </div>
            )}

            {isAnalyzing && (
              <div className="card text-center py-12">
                <Loader2 className="w-16 h-16 mx-auto text-blue-500 animate-spin mb-4" />
                <p className="text-lg font-semibold text-gray-700">{analysisStage}</p>
                <p className="text-sm text-gray-500 mt-2">
                  AI가 제품을 분석하고 있습니다...
                </p>
              </div>
            )}
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="mt-12 py-6 border-t border-gray-200 bg-white">
        <div className="max-w-7xl mx-auto px-4 text-center text-sm text-gray-600">
          <p>ChemicalGuard AI v1.0.0 | Powered by VLM Technology</p>
          <p className="mt-1">공공 AX 프로젝트 - 슈퍼브에이아이</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
