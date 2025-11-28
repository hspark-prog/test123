import { RiskLevel } from '../types';
import { AlertTriangle, CheckCircle, AlertCircle } from 'lucide-react';

interface RiskBadgeProps {
  riskLevel: RiskLevel;
}

const RiskBadge: React.FC<RiskBadgeProps> = ({ riskLevel }) => {
  const getBadgeConfig = () => {
    switch (riskLevel) {
      case 'HIGH':
        return {
          icon: AlertTriangle,
          text: '높은 위험',
          className: 'risk-badge risk-badge-high',
          description: '음식으로 오인될 가능성이 매우 높습니다',
        };
      case 'MEDIUM':
        return {
          icon: AlertCircle,
          text: '중간 위험',
          className: 'risk-badge risk-badge-medium',
          description: '부분적으로 음식과 유사합니다',
        };
      case 'LOW':
        return {
          icon: CheckCircle,
          text: '낮은 위험',
          className: 'risk-badge risk-badge-low',
          description: '명백하게 생활화학제품입니다',
        };
    }
  };

  const config = getBadgeConfig();
  const Icon = config.icon;

  return (
    <div className="flex flex-col items-center space-y-2">
      <div className={config.className}>
        <div className="flex items-center space-x-2">
          <Icon className="w-6 h-6" />
          <span>{config.text}</span>
        </div>
      </div>
      <p className="text-sm text-gray-600 text-center">{config.description}</p>
    </div>
  );
};

export default RiskBadge;
