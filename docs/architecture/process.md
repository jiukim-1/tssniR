# 웹사이트 시스템 아키텍처 및 프로세스 명세서

## 1. 시스템 아키텍처 흐름

사용자가 웹사이트에 접속하고, 콘텐츠를 탐색하고, 필요하면 문의를 남기는 전체 흐름입니다.

1. 사용자가 브라우저로 사이트에 접속합니다.
2. 프론트엔드가 홈, 소개, 사례, 상세, 문의 화면을 렌더링합니다.
3. 정적 콘텐츠는 저장소의 TypeScript 데이터 모듈 또는 MDX에서 읽어 빌드 시 생성합니다.
4. 문의 폼은 Next.js Route Handler가 요청을 검증하고 처리합니다.
5. 제출된 문의는 저장되고, 운영자는 상태를 확인합니다.
6. 분석 도구와 오류 추적 도구가 방문과 실패를 기록합니다.

## 2. 확정 아키텍처

웹사이트는 복잡한 마이크로서비스보다 단순하고 유지보수하기 쉬운 구조가 적합합니다.

* **Frontend:** Next.js App Router + React + TypeScript
* **Content Layer:** TypeScript 데이터 모듈 + 선택적 MDX
* **API:** 문의 제출용 Next.js Route Handler
* **Validation:** Zod 서버 검증
* **Database:** Neon PostgreSQL + Drizzle ORM
* **Deployment:** GitHub Pages(정적 프로토타입), Vercel(Next.js Preview/Production)
* **Observability:** Sentry, 승인된 분석 도구, Vercel 배포 로그

## 3. 프로젝트 디렉토리 예시

```text
website
 ┣ 📂 docs
 ┣ 📂 public
 ┣ 📂 src
 ┃ ┣ 📂 app
 ┃ ┣ 📂 components
 ┃ ┣ 📂 content
 ┃ ┣ 📂 db
 ┃ ┣ 📂 lib
 ┃ ┣ 📂 styles
 ┃ ┗ 📂 types
 ┣ 📂 tests
 ┣ 📜 package.json
 ┗ 📜 README.md
```

## 4. 계층별 역할 분리

* **Components:** 버튼, 카드, 헤더, 푸터처럼 반복되는 화면 조각을 관리합니다.
* **Pages/Routes:** 각 URL의 화면 책임만 가집니다.
* **Services:** 폼 제출, 데이터 변환, 외부 API 호출을 처리합니다.
* **Models/Content:** 사이트에서 보여줄 데이터 구조를 관리합니다.

## 5. 데이터 구조 예시

웹사이트가 동적 데이터를 일부라도 가진다면 다음 구조가 자연스럽습니다.

| 항목 | 핵심 필드 | 역할 |
| :--- | :--- | :--- |
| **Pages** | `id`, `slug`, `title`, `description` | 페이지 메타데이터와 라우팅 정보 |
| **Sections** | `id`, `page_id`, `type`, `content` | 페이지 내부 섹션 구성 |
| **CaseStudies** | `id`, `slug`, `title`, `summary`, `image`, `tags` | 프로젝트 사례와 상세 경로 데이터 |
| **Inquiries** | `id`, `inquiryType`, `name`, `email`, `company`, `office`, `message`, `privacyConsent`, `consentedAt`, `status`, `source`, `createdAt`, `retentionUntil`, `deletedAt` | 문의 제출·동의·보존·처리 상태 기록 |
| **Admins** | 후속 설계 | MVP 범위에서 제외 |

## 6. 도메인별 업무 프로세스

### 6.1 프론트엔드 업무 프로세스

| 업무 영역 | 핵심 구현 프로세스 |
| :--- | :--- |
| **공통 레이아웃** | 헤더, 푸터, CTA, 섹션 간격 규칙 구현 |
| **홈 화면** | 히어로, 핵심 요약, 대표 이미지, 이동 버튼 구성 |
| **소개/전략 화면** | 브랜드 스토리, 강점, 작업 원칙 표현 |
| **사례/상세 화면** | 카드 목록, 필터, 상세 레이아웃 구성 |
| **문의 화면** | 폼, 검증, 제출 완료 상태, 오류 메시지 처리 |

### 6.2 백엔드 또는 콘텐츠 처리 프로세스

| 업무 영역 | 핵심 구현 프로세스 |
| :--- | :--- |
| **문의 처리** | 입력값 검증, 저장, 알림 전송 |
| **콘텐츠 제공** | 페이지와 섹션 데이터를 읽어 프론트엔드에 전달 |
| **운영 관리** | MVP에서는 저장소 기반 콘텐츠 편집과 DB 콘솔로 처리 |
| **분석/로그** | 방문, 오류, 폼 제출 실패 기록 |

## 7. 개발 흐름

### Phase 1: 기획 및 정보 구조
* 사이트맵과 콘텐츠 구조 확정
* 레이아웃과 화면 우선순위 결정
* 기술 스택과 데이터 경계 확정

### Phase 2: 디자인 시스템과 와이어프레임
* 공통 컴포넌트 목록 정의
* 디자인 토큰과 반응형 기준 확정
* 주요 화면과 상태별 와이어프레임 승인

### Phase 3: Next.js 기반 이관 및 프론트엔드 구현
* 홈, 소개, 사례, 상세, 문의 화면 구현
* 반응형 레이아웃과 공통 UI 적용
* 이미지, 애니메이션, 스크롤 경험 정리

### Phase 4: 콘텐츠 및 문의 기능 연결
* 문의 폼과 저장 로직 연결
* 메타데이터와 분석 도구 적용
* 프로젝트·뉴스·인증·지사 콘텐츠 데이터 분리

### Phase 5: 품질 검증
* 성능, 접근성, SEO 검증
* 자동 테스트와 콘텐츠 검증

### Phase 6: 배포 및 운영
* GitHub Pages 프로토타입과 Vercel 운영 환경 역할 분리
* Vercel Preview/Production 배포 파이프라인 구성
* 로그와 오류 모니터링 설정

### Phase 7: 운영 문서 정리와 반복 개선
* README와 운영 절차 갱신
* 사용자 피드백 기반 개선

상세 기술 결정과 제외 범위는 `technology_stack.md`를 따른다.
