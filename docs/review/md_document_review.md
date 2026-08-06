# Markdown 문서 통합 요약 및 정합성 검토

> 문서 상태: 작성 당시 Markdown 문서 집합을 검토한 시점 기록이며 현재 문서 역할의 기준이 아니다.
>
> 현재 문서 역할과 충돌 처리는 [Markdown 문서 역할 정의 및 거버넌스 보고서](document_role_definition_report.md)를 따른다.

이 문서는 저장소 내 모든 `.md` 파일의 목적, 실행 방향, 핵심 내용을 한눈에 정리하고, 문서 간 정합성/적합성/방향성을 함께 검토한 결과입니다.

## 1. 문서별 요약

| 파일 | 의도 | 핵심 내용 요약 | 실행 방향성 |
|---|---|---|---|
| `ai_system_prompt.md` | 최상위 운영 원칙 정의 | 웹사이트 프로젝트 역할, 문서 주입 우선순위, 보안 가드레일, 사이트 구조, 개발 Phase를 규정 | 모든 답변과 구현의 기준점 |
| `project_direction_design.md` | 프로젝트 비전/방향 정리 | TAESUNG S&I 기업 웹사이트, 반응형 구조, 콘텐츠 우선 원칙, 단계별 구현 방향 제시 | 제품 방향성과 기능 우선순위 결정 |
| `considerations.md` | 리스크/설계 보강 | 아키텍처 흐름, 콘텐츠 모델, 반응형, 접근성, SEO, 폼 보안 강조 | 구현 전 사전 검토 체크리스트 |
| `technology_stack.md` | 기술 결정 | Next.js, 콘텐츠, 문의 API, DB, 배포, 테스트 스택과 제외 범위 확정 | 기술 구현의 단일 기준 |
| `deployment_strategy.md` | 배포 환경 결정 | GitHub Pages와 Vercel Preview/Production의 역할 및 전환 기준 | 환경별 배포 기준 |
| `roadmap_guide.md` | 실행 로드맵 | 기획→디자인 시스템→구현→운영 기능→검증→배포 흐름 정리 | 전체 프로젝트 생애주기 가이드 |
| `todo-list.md` | 실행 체크리스트 | 단계별 작업 항목을 실제 수행 가능한 작업 단위로 쪼갬 | 당장 할 일 관리용 |
| `README.md` | 저장소 소개 | 웹사이트 리뉴얼 프로젝트의 진입점과 참고 문서 연결 | 프로젝트 소개 문서 |
| `action_guideline.md` | 초기 실행 절차 | 사이트 뼈대, 콘텐츠 연결, 공통 레이아웃, 상세/문의 기능, 배포 검증 순서 제시 | 초기 셋업/구현 순서 안내 |
| `process.md` | 시스템 구조 명세 | 프론트엔드/콘텐츠 레이어/선택적 백엔드 역할 분리, 데이터 구조, 단계별 개발 흐름 정리 | 설계서 겸 구현 설명서 |
| `rules.md` | 프롬프트/LLM 제어 규칙 | Temperature, Top_P, Max Tokens, CoT, RAG, ReAct 등 프롬프트 엔지니어링 지침 | AI 프롬프트 설계 참고서 |
| `functional_specification_document.md` | 화면/기능 명세 | 홈, 소개, 사례, 상세, 문의, 운영 기능과 정책을 정의 | 프론트엔드/UX 구현 기준 |
| `site_map.md` | URL 기준 | 21개 현재 경로와 Next.js 목표 경로 정의 | 라우팅의 단일 기준 |
| `current_implementation_status.md` | 구현 상태 | 실작동·시안·미구현·보류와 MVP 완료 조건 정의 | 완료 판정의 단일 기준 |
| `work_instruction.md` | GitHub Education 기반 도구 활용 지침 | 초보 개발자가 상황별 도구, 사용 시점, 비용과 혜택 종료 대응을 판단하도록 설명 | 도구 선택 가이드 |

## 2. 문서 간 공통 방향성

- 모든 문서는 **TAESUNG S&I 기업·B2B 전환 웹사이트**를 중심으로 정렬되어 있습니다.
- 핵심 공통축은 다음 5가지입니다.
  1. 정보 구조 → 화면 설계 → 컴포넌트 구현 → 반응형 적용
  2. 콘텐츠 정리 → 상세 페이지 연결 → 문의 또는 전환 동선 구성
  3. 모바일 우선 및 접근성 기준 유지
  4. 문의 API는 MVP에 포함하고 CMS는 운영 요구 확인 후 검토
  5. 보안/운영 방어(입력 검증, 시크릿 분리, 오류 추적)

## 3. 정합성/적합성/방향성 검토

### 3.1 정합성이 좋은 부분

- `ai_system_prompt.md`, `project_direction_design.md`, `considerations.md`, `process.md`, `functional_specification_document.md`는 모두 같은 웹사이트 비전을 공유합니다.
- 정보 구조, 반응형, 접근성, SEO, 문의 폼, 배포 검증 방향이 일관됩니다.
- 보안 원칙(`.env`, 하드코딩 금지, 입력 검증, 시크릿 분리)은 여러 문서에서 반복적으로 강화되고 있습니다.

### 3.2 일부 어긋나는 부분

1. 문서 역할 중복/경계 모호성
   - `project_direction_design.md`, `considerations.md`, `process.md`가 모두 구조와 구현 흐름을 일부 중복 설명합니다.
   - 현재는 상호 보완적이지만, 장기적으로는 비전 문서, 설계 문서, 실행 문서로 더 명확히 분리하면 좋습니다.

2. README 구현 단계 정보 보강 필요
   - `README.md`를 생성해 현재 상태와 문서 진입점을 정리했습니다. Next.js 초기화 후 실제 설치·실행·테스트·배포 명령을 추가해야 합니다.

3. 범용 프롬프트 문서의 범위
   - `rules.md`는 LLM 활용 참고서이며 제품 요구사항이나 기술 결정 문서가 아닙니다. 웹사이트 구현 판단에서 `technology_stack.md`보다 우선하지 않습니다.

## 4. 우선 정리하면 좋은 항목

1. 실제 구현 스택 확정 — 완료
   - Next.js App Router와 Route Handler를 한 애플리케이션에서 사용하고, 문의 데이터만 PostgreSQL에 저장하는 것으로 확정했습니다.

2. README 보강 — 부분 완료
   - 프로젝트 개요와 문서 링크를 추가했습니다. 본개발 초기화 후 명령과 화면 예시를 추가합니다.

3. 문서별 책임 분리 명확화
   - `ai_system_prompt.md`: 규칙/우선순위
   - `project_direction_design.md`: 프로젝트 비전
   - `considerations.md`: 리스크/가드레일
- `process.md`: 시스템 구조
- `technology_stack.md`: 기술 선택과 구현 경계
   - `functional_specification_document.md`: UI/기능 명세
   - `todo-list.md`: 실행 체크리스트

## 5. 한 줄 결론

문서의 기술 선택, 21개 URL, 구현 상태, 배포 환경 경계가 정리되었습니다. 이후에는 `site_map.md`, `current_implementation_status.md`, `todo-list.md`를 구현 변경과 함께 갱신해야 합니다.
