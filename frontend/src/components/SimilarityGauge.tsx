interface SimilarityGaugeProps {
  score: number;
}

const SimilarityGauge: React.FC<SimilarityGaugeProps> = ({ score }) => {
  const getColorClass = () => {
    if (score >= 70) return 'bg-red-500';
    if (score >= 40) return 'bg-yellow-500';
    return 'bg-green-500';
  };

  const getRiskCategory = () => {
    if (score >= 70) return '높은 위험';
    if (score >= 40) return '중간 위험';
    return '낮은 위험';
  };

  return (
    <div className="space-y-3">
      <div className="flex justify-between items-center">
        <span className="text-lg font-semibold text-gray-700">식품 유사도</span>
        <span className="text-3xl font-bold text-gray-900">{score.toFixed(1)}%</span>
      </div>

      {/* Progress Bar */}
      <div className="w-full bg-gray-200 rounded-full h-6 overflow-hidden">
        <div
          className={`h-full ${getColorClass()} transition-all duration-500 ease-out flex items-center justify-end pr-2`}
          style={{ width: `${score}%` }}
        >
          {score > 10 && <span className="text-xs font-bold text-white">{score.toFixed(0)}%</span>}
        </div>
      </div>

      {/* Legend */}
      <div className="space-y-2 text-sm">
        <div className="flex items-center justify-between py-2 border-b border-gray-200">
          <span className="text-gray-600">판정 기준</span>
          <span className="font-semibold text-gray-800">{getRiskCategory()}</span>
        </div>
        <div className="grid grid-cols-3 gap-2 text-xs text-gray-600">
          <div className="flex items-center space-x-1">
            <div className="w-3 h-3 bg-green-500 rounded"></div>
            <span>0-39%: 낮음</span>
          </div>
          <div className="flex items-center space-x-1">
            <div className="w-3 h-3 bg-yellow-500 rounded"></div>
            <span>40-69%: 중간</span>
          </div>
          <div className="flex items-center space-x-1">
            <div className="w-3 h-3 bg-red-500 rounded"></div>
            <span>70-100%: 높음</span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SimilarityGauge;
