# 🗺️ PDF RAG AI 챗봇 서비스: 통합 시스템 아키텍처 및 프로세스 명세서

## 1. 시스템 아키텍처 다이어그램 (데이터 흐름도)

사용자가 서비스에 접속하여 결제하고, PDF를 업로드한 뒤 AI와 대화하는 전체 파이프라인입니다.

1. **사용자 접속 및 인증:** 사용자가 프론트엔드 웹에 접속하여 회원가입을 진행하며, 백엔드에서 Twilio API를 호출해 SMS 인증(2FA)을 완료합니다.
2. **구독 및 결제 (선택):** 사용자가 Pro 플랜을 선택하면 프론트엔드에서 Stripe Checkout 창을 띄우고, 결제 성공 시 백엔드 Webhook이 작동하여 DB의 유저 등급을 업데이트하고 SendGrid로 영수증을 발송합니다.
3. **PDF 업로드 (Ingestion):** 사용자가 PDF를 업로드하면 백엔드가 파일을 수신하여 클라우드 스토리지에 안전하게 저장합니다.
4. **데이터 파싱 및 벡터화 (RAG 1단계):** 백엔드가 PDF에서 텍스트를 추출하고, 이를 작은 조각(Chunk)으로 쪼갠 뒤, OpenAI 임베딩 API를 사용해 숫자 벡터로 변환하여 벡터 DB에 저장합니다.
5. **AI 채팅 질의응답 (RAG 2단계):** 사용자가 채팅창에 질문을 입력하면, 백엔드가 질문을 벡터화하여 DB에서 가장 유사한 문서 조각을 검색(Retrieve)합니다.
6. **응답 생성 및 스트리밍:** 검색된 문서 내용과 사용자의 질문을 조합하여 OpenAI API에 전송(Generate)하고, 완성된 답변을 프론트엔드에 실시간(Streaming)으로 뿌려줍니다.

---

## 2. 폴리글랏 마이크로서비스 아키텍처 (Polyglot MSA)

파이썬(Python)과 Node.js를 동시에 사용하는 하이브리드 아키텍처입니다. 각 언어가 가장 잘하는 일에 집중하도록 역할을 완벽하게 분리하여 현대적인 AI SaaS의 구조를 따릅니다.

* **[Frontend] Next.js (React):** 사용자 UI/UX 담당. 모든 API 요청은 Node.js 서버로 보냅니다.
* **[Backend 1] Node.js (Express/NestJS):** 메인 웹 서버(API Gateway & Web Core)입니다. 클라이언트의 요청을 받아 인증/결제를 처리하고, AI 작업이 필요할 경우 내부 네트워크를 통해 Python 서버로 작업을 위임합니다.
* **[Backend 2] Python (FastAPI):** AI 전용 마이크로서비스(AI & Data Engine)입니다. Node.js 서버의 요청을 받아 RAG 파이프라인(PDF 텍스트 추출, Chunking, OpenAI 임베딩 로직, 벡터 DB 검색)을 실행하고 결과를 Node.js로 반환합니다.
* **[Database] MongoDB Atlas:** 메인 데이터 및 벡터(Vector) 데이터를 모두 저장하는 중앙 데이터베이스입니다.

---

## 3. 프로젝트 디렉토리 트리 (Monorepo Structure)

하나의 저장소(Repository) 안에서 프론트엔드와 두 개의 백엔드를 각각 폴더로 나누어 관리하는 직관적인 모노레포(Monorepo) 방식입니다.

```text
📦 pdf-rag-saas-project
 ┣ 📂 .github                # CI/CD 파이프라인 (GitHub Actions)
 ┣ 📂 frontend               # [프론트엔드] Next.js / React
 │ ┣ 📂 public               # 정적 자원 (이미지, 아이콘)
 │ ┣ 📂 src
 │ │ ┣ 📂 components         # 재사용 가능한 UI 컴포넌트 (버튼, 모달)
 │ │ ┣ 📂 pages              # 라우팅 페이지 (로그인, 메인, 채팅방)
 │ │ ┣ 📂 hooks              # 커스텀 훅 (API 호출, 상태 관리)
 │ │ ┗ 📂 styles             # 글로벌 CSS 및 Tailwind 설정
 │ ┗ 📜 package.json
 ┃
 ┣ 📂 backend-node           # [메인 백엔드] Node.js (인증, 결제, 라우팅)
 │ ┣ 📂 src
 │ │ ┣ 📂 config             # 환경 변수, DB 연결 설정
 │ │ ┣ 📂 controllers        # API 엔드포인트 및 HTTP 응답 처리
 │ │ ┣ 📂 services           # 핵심 비즈니스 로직 (결제, 유저 권한)
 │ │ ┣ 📂 models             # MongoDB Mongoose 스키마 (Users, Sessions)
 │ │ ┣ 📂 middlewares        # JWT 검증, Rate Limiting, 에러 핸들러
 │ │ ┗ 📂 utils              # 공통 유틸리티 (로거, 헬퍼 함수)
 │ ┣ 📜 .env                 # API 키 및 시크릿 (Git에서 제외)
 │ ┗ 📜 package.json
 ┃
 ┣ 📂 backend-python         # [AI 마이크로서비스] Python FastAPI (RAG 로직)
 │ ┣ 📂 app
 │ │ ┣ 📂 api                # 라우터 (엔드포인트 매핑)
 │ │ ┣ 📂 core               # 시스템 설정, 보안, 공통 의존성
 │ │ ┣ 📂 services           # RAG 엔진 (PDF 파서, Chunking, OpenAI 통신)
 │ │ ┣ 📂 db                 # MongoDB Vector Search 쿼리 모듈
 │ │ ┗ 📂 schemas            # Pydantic 데이터 검증 모델 (입출력 타입)
 │ ┣ 📜 .env                 # OpenAI API 키 등
 │ ┗ 📜 requirements.txt     # 파이썬 라이브러리 목록
 ┃
 ┗ 📜 README.md              # 프로젝트 전체 통합 가이드
```

---

## 4. 계층별 역할 분리 (Separation of Concerns)

백엔드 폴더 내부(`controllers`, `services`, `models`)는 철저하게 역할을 나누어 코드가 섞이지 않도록(Spaghetti Code 방지) 설계합니다.

* **Controllers (요청/응답 계층):** 프론트엔드로부터 들어오는 HTTP 요청(`GET`, `POST`)을 받습니다. 넘어온 데이터(`Params`, `Body`)에 이상이 없는지 확인한 뒤, 실제 작업은 Service 계층으로 넘깁니다. 작업이 끝나면 JSON 형태로 응답을 내려줍니다. (비즈니스 로직 절대 작성 금지)
* **Services (비즈니스 로직 계층):** 애플리케이션의 '두뇌'입니다. 결제 금액을 계산하거나, PDF를 쪼개거나, AI 모델과 통신하는 등의 핵심 로직이 이곳에 작성됩니다.
* **Models/DB (데이터 액세스 계층):** 데이터베이스와 직접 소통하는 유일한 곳입니다. Service 계층의 요청을 받아 DB에 데이터를 저장하거나 검색해 옵니다.

---

## 5. 데이터베이스 (MongoDB) 테이블 스키마

데이터가 어떻게 구조화되어 저장되는지 보여주는 핵심 뼈대입니다.

| 컬렉션명 (Collection) | 핵심 필드 (Fields) | 역할 (Purpose) |
| :--- | :--- | :--- |
| **Users** | `_id`, `email`, `password`, `is_verified`, `plan(free/pro)`, `stripe_id` | 사용자 계정 및 구독 상태, 권한 관리 |
| **Documents** | `_id`, `user_id`, `file_name`, `file_url`, `created_at` | 업로드된 원본 PDF 파일의 메타데이터 |
| **Vectors(Chunks)** | `_id`, `doc_id`, `chunk_text`, `embedding_vector` | 텍스트를 쪼갠 조각과 AI 검색을 위한 수치화 데이터 |
| **Chat_Sessions** | `_id`, `doc_id`, `user_id`, `created_at` | 특정 PDF 문서와 매핑된 채팅방 고유 정보 |
| **Messages** | `_id`, `session_id`, `role(user/ai)`, `content`, `tokens_used` | 채팅방 내에서 오가는 실제 대화 기록 및 토큰 비용 로깅 |

---

## 6. 도메인별 업무 프로세스

### 6.1 프론트엔드 (React/Next.js) 업무 프로세스
사용자의 눈에 보이는 화면(UI)과 사용자 경험(UX)을 처리하는 영역입니다.

| 업무 영역 | 핵심 구현 프로세스 (Tasks) |
| :--- | :--- |
| **인증 UI (Auth)** | 로그인/회원가입 폼 화면 구현, Twilio 2FA 인증번호 입력 모달 제작, JWT 토큰 클라이언트 저장 로직 |
| **결제 UI (Stripe)** | Free/Pro 플랜 가격표 화면 설계, 구독 버튼 클릭 시 Stripe 결제 페이지(Checkout) 라우팅 처리 |
| **문서 업로드 UI** | Drag & Drop 파일 업로드 영역 구현, 업로드 진행률(Progress Bar) 표시, 용량/확장자(PDF) 제한 알림 |
| **채팅 UI (Chat)** | 메신저 형태의 대화창 및 입력창 구현, AI가 타이핑하듯 렌더링되는 스트리밍 텍스트 처리, 로딩 스피너 구현 |

### 6.2 백엔드 (Node.js/Python) 업무 프로세스
보이지 않는 곳에서 데이터를 처리하고 외부 SaaS(OpenAI, Stripe 등)와 통신하는 영역입니다.

| 업무 영역 | 핵심 구현 프로세스 (Tasks) |
| :--- | :--- |
| **인증/보안 로직** | 이메일/비밀번호 해싱 및 검증, JWT 발급 로직, Twilio 연동, API 요청 권한 제어 미들웨어 작성 |
| **비용/결제 제어** | API 호출 횟수(Rate Limit) 추적 미들웨어, Stripe Webhook 수신 라우터, SendGrid 이메일 자동 발송 |
| **RAG 파이프라인** | PDF 파일 수신 및 스토리지 저장, 문서 텍스트 파싱 및 청크(Chunk) 분할, 임베딩 후 DB 적재 |
| **AI 통신 로직** | 유저 질문 벡터화 및 DB 유사도 검색(Cosine Similarity), 시스템 프롬프트 조립, OpenAI 응답 스트리밍 구현 |
| **모니터링 (Ops)** | Sentry를 통한 백엔드 크래시 및 에러 로깅, Datadog 에이전트를 통한 API 응답 속도/트래픽 모니터링 |

---

## 7. 고도화 워크플로우 로드맵 (Phased Roadmap)

단순한 MVP를 넘어 생산성 높은 서비스로 발전시키기 위한 단계별 접근법입니다.

### Phase 1: 기반 인프라 설계 (Foundation)
* GitHub Repository 생성 및 모노레포 폴더 구조 세팅
* Node.js 및 Python 서버 초기화, 포트 분리 (예: Node는 3000, Python은 8000)
* MongoDB Atlas 클러스터 생성 및 각 서버 연결 테스트
* 기본 에러 핸들링 및 로거(Logger) 세팅

### Phase 2: 코어 웹 생태계 구축 (Node.js + Frontend)
* JWT 기반 유저 회원가입/로그인 구현 및 Twilio 2FA 연동
* Stripe 결제 모듈 연동 및 Webhook을 통한 구독 상태(Free/Pro) 업데이트 로직
* 프론트엔드 기본 뷰(대시보드, 업로드 UI, 채팅창 UI) 구현

### Phase 3: AI RAG 엔진 구축 (Python FastAPI)
* PDF 파일 수신 엔드포인트 개발 및 스토리지 임시 저장
* 문서 텍스트 파싱, Chunking(토큰 단위 분할) 및 OpenAI 임베딩 구현
* MongoDB Vector DB를 활용한 문서 조각 유사도 검색(Retrieval) 로직 완성

### Phase 4: 마이크로서비스 연동 및 실시간 채팅 구현
* Node.js와 Python 서버 간의 내부 통신 로직 구현 (Axios 또는 내부 REST 호출)
* 프론트엔드 ↔ Node.js ↔ Python 서버로 이어지는 채팅 스트리밍(Server-Sent Events) 구축
* 비용 폭탄 방지를 위한 API 호출 횟수 제한(Rate Limiting) 미들웨어 적용

### Phase 5: 프로덕션 배포 및 DevOps (Ops)
* DigitalOcean 또는 AWS를 활용한 클라우드 서버 배포 (Docker 활용 권장)
* Sentry 연동을 통해 프론트/백엔드에서 발생하는 에러 실시간 모니터링
* GitHub Actions를 활용한 CI/CD(자동 빌드 및 배포) 파이프라인 구축