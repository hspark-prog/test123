# ChemicalGuard AI

**식품모양 생활화학제품 AI 판독 서비스**

VLM(Vision-Language Model) 기반의 생활화학제품 식품 오인 위험 자동 판독 서비스입니다.

---

## 📋 프로젝트 개요

본 프로젝트는 사용자가 생활화학제품 이미지를 업로드하면 AI가 해당 제품의 식품 오인 위험도를 **HIGH(높은 위험) / MEDIUM(중간 위험) / LOW(낮은 위험)** 3단계로 자동 판정하고, 위험도 점수, 유사도, 상세 판단 근거를 제시하는 PoC 시스템입니다.

### 주요 목표

- ✅ **안전성 강화**: 식품모양 생활화학제품으로 인한 오인·섭취 사고 사전 차단
- ⚡ **신속한 판정**: AI 기반 자동 판독으로 판정 시간 단축 (목표: 3초 이내)
- 🎯 **객관성 확보**: 주관적 판단 배제 및 일관된 평가 기준 적용
- 🔗 **현장 적용성**: 초록누리 시스템, 검사기관, 온라인 플랫폼 연동 가능한 API 제공

### 핵심 성능 지표

| 지표 | 목표치 |
|------|--------|
| 판독 정확도 | 80% 이상 |
| 평균 처리시간 | 3초 이내 |
| API 응답속도 | 1초 이내 |
| 시스템 가용성 | 99% 이상 |

---

## 🏗️ 시스템 아키텍처

```
┌──────────────────────────────────────────────────────┐
│          프론트엔드 (React + TypeScript)             │
│            Tailwind CSS + Vite                       │
└─────────────┬────────────────────────────────────────┘
              │
              ▼
┌──────────────────────────────────────────────────────┐
│          백엔드 API (FastAPI + Python)               │
│         - 이미지 전처리 (PIL/Pillow)                 │
│         - VLM 서비스 (Claude/OpenAI)                 │
│         - 앙상블 판정 엔진                           │
└─────────┬────────────────┬───────────────────────────┘
          │                │
          ▼                ▼
    ┌──────────┐    ┌──────────┐
    │ Claude   │    │  Redis   │
    │ OpenAI   │    │ (Cache)  │
    │   API    │    │ Optional │
    └──────────┘    └──────────┘
```

---

## 🚀 빠른 시작

### 사전 요구사항

- **Docker & Docker Compose** (권장)
- 또는:
  - Python 3.11+
  - Node.js 18+
  - npm 또는 yarn

### 환경 변수 설정

#### 1. 백엔드 환경 변수

```bash
cd backend
cp .env.example .env
```

`.env` 파일에 API 키를 설정하세요:

```env
# AI Model API Keys (둘 중 하나만 필요)
ANTHROPIC_API_KEY=your_anthropic_api_key_here
# OPENAI_API_KEY=your_openai_api_key_here

# 사용할 모델 선택 (true: Claude, false: OpenAI)
USE_ANTHROPIC=true
```

#### 2. 프론트엔드 환경 변수 (선택사항)

```bash
cd frontend
cp .env.example .env
```

---

## 🐳 Docker로 실행 (권장)

### 기본 실행 (백엔드 + 프론트엔드)

```bash
# 프로젝트 루트 디렉토리에서
docker-compose up -d
```

서비스 접속:
- **프론트엔드**: http://localhost:3000
- **백엔드 API**: http://localhost:8000
- **API 문서**: http://localhost:8000/docs

### Redis 캐싱 포함 실행

```bash
docker-compose --profile with-cache up -d
```

### PostgreSQL DB 포함 실행

```bash
docker-compose --profile with-db up -d
```

### 전체 서비스 실행 (캐싱 + DB)

```bash
docker-compose --profile with-cache --profile with-db up -d
```

### 중지

```bash
docker-compose down
```

---

## 💻 로컬 개발 환경 실행

### 백엔드 실행

```bash
cd backend

# 가상환경 생성 및 활성화
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# .env 파일 설정 (위 참조)

# 서버 실행
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

백엔드 API 문서: http://localhost:8000/docs

### 프론트엔드 실행

```bash
cd frontend

# 의존성 설치
npm install

# 개발 서버 실행
npm run dev
```

프론트엔드 앱: http://localhost:5173

---

## 📁 프로젝트 구조

```
chemical-product-detector/
├── backend/                    # FastAPI 백엔드
│   ├── app/
│   │   ├── api/
│   │   │   └── endpoints/
│   │   │       └── predict.py  # 예측 API 엔드포인트
│   │   ├── core/
│   │   │   └── config.py       # 설정 관리
│   │   ├── models/
│   │   │   └── schemas.py      # Pydantic 스키마
│   │   ├── services/
│   │   │   ├── image_processor.py  # 이미지 전처리
│   │   │   ├── vlm_service.py      # VLM 통합
│   │   │   └── ensemble.py         # 앙상블 판정
│   │   └── main.py             # FastAPI 앱
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
│
├── frontend/                   # React 프론트엔드
│   ├── src/
│   │   ├── components/
│   │   │   ├── ImageUpload.tsx     # 이미지 업로드
│   │   │   ├── AnalysisResult.tsx  # 분석 결과 표시
│   │   │   ├── RiskBadge.tsx       # 위험도 배지
│   │   │   └── SimilarityGauge.tsx # 유사도 게이지
│   │   ├── services/
│   │   │   └── api.ts          # API 클라이언트
│   │   ├── types/
│   │   │   └── index.ts        # TypeScript 타입
│   │   ├── App.tsx             # 메인 앱
│   │   └── main.tsx
│   ├── package.json
│   ├── Dockerfile
│   └── nginx.conf
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

## 🎯 주요 기능

### 1. 이미지 업로드 및 전처리

- **드래그 앤 드롭** 또는 클릭하여 이미지 업로드
- 지원 형식: JPG, PNG (최대 5MB)
- 자동 리사이징: 512x512px
- 밝기/대비 자동 보정

### 2. VLM 기반 AI 분석

#### 분석 항목:
- ✅ **색상**: 식품과 유사한 밝은 색상 감지
- ✅ **형태**: 젤리, 캔디, 음료병 등 식품 형태 인식
- ✅ **용기**: 투명도 및 식품 포장 유사성 분석
- ✅ **라벨**: 경고문구 명확성 평가
- ✅ **텍스트**: OCR로 경고문구 추출

#### 지원 모델:
- **Claude 3.5 Sonnet** (Anthropic) - 기본값
- **GPT-4 Vision** (OpenAI)

### 3. 위험도 판정

| 위험도 | 유사도 | 설명 |
|--------|--------|------|
| 🔴 **HIGH** | 70-100% | 음식으로 오인할 확률 매우 높음 |
| 🟡 **MEDIUM** | 40-69% | 부분적으로 음식과 유사함 |
| 🟢 **LOW** | 0-39% | 명백하게 생활화학제품임 |

### 4. 상세 분석 결과

- 📊 식품 유사도 점수 (0-100%)
- 🎯 판정 신뢰도 (0-100%)
- 📝 상세 설명 (2-3문장)
- 🏷️ 감지된 특징 목록
- 📄 OCR 텍스트
- ⏱️ 처리 시간

### 5. 결과 내보내기

- 📥 텍스트 리포트 다운로드
- 📋 초록누리 시스템 연동 준비 (API 제공)

---

## 🔌 API 사용법

### 엔드포인트

#### POST /api/v1/predict

제품 이미지를 분석하여 위험도를 판정합니다.

**요청:**

```bash
curl -X POST "http://localhost:8000/api/v1/predict" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "image=@product.jpg" \
  -F "product_id=CHEM20251001001" \
  -F "product_name=수박젤리" \
  -F "manufacturer=ABC화학" \
  -F "category=실내방향제"
```

**응답:**

```json
{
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
      "is_positive": false
    }
  ],
  "ocr_text": ["독성", "삼키지 말 것"],
  "processing_time_ms": 2850.5
}
```

#### GET /api/v1/health

시스템 상태를 확인합니다.

```bash
curl -X GET "http://localhost:8000/api/v1/health"
```

---

## ⚙️ 설정

### 백엔드 주요 설정 (backend/app/core/config.py)

```python
# 위험도 임계값
HIGH_RISK_THRESHOLD = 70.0    # 70% 이상: HIGH
MEDIUM_RISK_THRESHOLD = 40.0  # 40-70%: MEDIUM

# 이미지 처리
MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB
TARGET_IMAGE_SIZE = (512, 512)

# VLM 모델 가중치
VLM_WEIGHT = 0.7
RECOGNITION_WEIGHT = 0.3
```

---

## 🧪 테스트

### 백엔드 테스트

```bash
cd backend
pytest
```

### 프론트엔드 빌드 테스트

```bash
cd frontend
npm run build
```

---

## 📊 성능 최적화

### 캐싱 전략

- **MD5 해시 기반** 중복 이미지 감지
- **Redis 캐싱** (선택사항)
- **24시간 TTL**

### 이미지 전처리 최적화

- 자동 압축 (최대 5MB)
- 해상도 표준화 (512x512px)
- 처리 시간: < 500ms

---

## 🔒 보안

- ✅ HTTPS 권장
- ✅ API 키 환경 변수 관리
- ✅ CORS 설정
- ✅ 파일 크기 및 타입 검증
- ✅ SQL Injection 방지 (Pydantic)

---

## 🚧 향후 개발 계획

### 1차년도 (PoC)
- [x] VLM 기반 판독 엔진 구현
- [x] 웹 대시보드 개발
- [x] REST API 제공
- [ ] 100개 샘플 데이터셋 검증
- [ ] 초록누리 시스템 연동

### 2차년도
- [ ] Recognition AI 통합 (YOLO, SAM)
- [ ] 정확도 85% 이상 달성
- [ ] 온라인 플랫폼 3개 연동
- [ ] 글로벌 버전 (영문)
- [ ] 모바일 앱 개발

---

## 🤝 기여

본 프로젝트는 공공 AX 프로젝트의 일환으로, 슈퍼브에이아이가 참여기업으로 개발하고 있습니다.

---

## 📄 라이선스

본 프로젝트는 공공기관 사용을 위한 프로젝트입니다.

---

## 📞 문의

- **프로젝트**: ChemicalGuard AI - 식품모양 생활화학제품 AI 판독 서비스
- **개발**: 슈퍼브에이아이
- **버전**: 1.0.0 (PoC)

---

## 🙏 감사의 말

- 환경부 및 KEITI (데이터 제공)
- 초록누리 시스템
- Anthropic (Claude API)
- OpenAI (GPT-4 Vision API)

---

**ChemicalGuard AI** - AI로 식품 오인 위험을 사전에 차단합니다
