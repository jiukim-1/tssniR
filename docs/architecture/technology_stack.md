# 기술 스택 결정서

> 상태: 확정  
> 결정일: 2026-08-06  
> 적용 범위: TAESUNG S&I 웹사이트 본개발

## 1. 결정 요약

| 영역 | 확정 기술 | 적용 원칙 |
|---|---|---|
| 런타임 | Node.js Active LTS | `.nvmrc`와 lockfile로 프로젝트 버전 고정 |
| 프론트엔드 | Next.js App Router + React + TypeScript | 지원 중인 안정 버전, TypeScript `strict` 사용 |
| 렌더링 | 정적 생성 우선, 필요한 경로만 서버 렌더링 | 회사·기술·홍보 콘텐츠는 빌드 시 생성 |
| 스타일 | Global CSS 디자인 토큰 + CSS Modules | 기존 `common.css`의 토큰을 이관하고 인라인 스타일 제거 |
| 콘텐츠 | TypeScript 데이터 모듈 + 필요 시 MDX | 프로젝트·뉴스·인증·지사 등 구조화 콘텐츠를 화면에서 분리 |
| 폼/API | Next.js Route Handler + Zod | 클라이언트와 서버 양쪽에서 검증하되 서버 검증을 최종 기준으로 사용 |
| 데이터베이스 | Neon PostgreSQL + Drizzle ORM | 1차로 문의 내역만 저장하며 마이그레이션을 코드로 관리 |
| 배포 | GitHub Pages + Vercel | Pages는 정적 프로토타입, Vercel은 Next.js Preview/Production |
| 테스트 | Vitest + Testing Library + Playwright | 단위·컴포넌트·핵심 사용자 흐름을 분리해 검증 |
| 품질 | ESLint + Prettier + Lighthouse CI | 빌드, 타입, 린트, 테스트, 주요 품질 지표를 CI에서 확인 |
| CI/CD | GitHub Actions | Pull Request 검증 후 Production 배포 |
| 관측 | Vercel 배포 로그 + Sentry + 개인정보 친화적 분석 도구 | 오류 추적을 우선하고 분석 도구는 동의 정책 확정 후 연결 |

패키지의 정확한 버전은 프로젝트 초기화 시 지원 중인 안정 버전을 설치하고 lockfile에 고정한다. 문서에는 빠르게 낡는 마이너 버전 번호를 하드코딩하지 않는다.

## 2. 선택 이유

현재 21개의 정적 HTML 화면은 정보 구조를 검증하는 와이어프레임으로 가치가 있지만 반복 마크업, 인라인 스타일, 정적 데이터가 누적되어 있다. Next.js App Router는 공통 레이아웃, 파일 기반 라우팅, 서버 컴포넌트, 메타데이터, 정적 생성과 Route Handler를 한 프로젝트에서 다룰 수 있어 현재 구조를 단계적으로 이관하기 적합하다.

Tailwind CSS는 도입하지 않는다. 기존 CSS에 색상, 간격, 반응형 규칙이 이미 있으므로 이를 디자인 토큰과 CSS Modules로 정리하는 편이 시각적 회귀와 불필요한 재작업을 줄인다.

초기 콘텐츠는 저장소에서 검토와 버전 관리가 가능한 TypeScript/MDX 파일로 관리한다. CMS는 실제 운영 담당자, 수정 빈도, 승인 흐름이 확인된 뒤 도입한다.

## 3. 렌더링 및 데이터 경계

- 홈, 회사소개, 기술소개, 교육/컨설팅, 홍보, 오시는 길은 정적 생성을 기본으로 한다.
- 프로젝트 목록과 상세는 파일 기반 데이터에서 정적 경로를 생성한다.
- 검색과 필터는 초기 데이터 규모에서는 클라이언트에서 수행하고 URL query parameter에 상태를 반영한다.
- 문의 제출만 서버 Route Handler를 사용한다.
- 문의 데이터는 PostgreSQL의 `inquiries` 테이블에 저장한다.
- 관리자 UI와 CMS는 MVP 범위에서 제외한다. 초기 문의 처리는 DB 콘솔과 알림으로 운영하며, 관리자 요구가 확정되면 별도 명세 후 추가한다.

## 4. 문의 처리 기준

1. 브라우저는 사용자 편의를 위한 즉시 검증을 수행한다.
2. Route Handler는 Zod 스키마로 모든 값을 다시 검증한다.
3. 개인정보 동의가 없거나 허용 범위를 벗어난 입력은 저장하지 않는다.
4. honeypot, 요청 빈도 제한, 요청 크기 제한을 기본 적용한다.
5. 자동화 공격이 확인되면 CAPTCHA를 추가한다.
6. DB 저장 성공 이후에만 사용자에게 접수 완료를 표시한다.
7. 시크릿은 서버 환경 변수로만 관리하며 `NEXT_PUBLIC_` 접두사를 사용하지 않는다.
8. 개인정보 보존 기간과 삭제 절차는 공개 전 운영 책임자의 승인을 받는다.

## 5. 목표 디렉터리 구조

```text
website/
├─ docs/
├─ public/
│  ├─ images/
│  └─ fonts/
├─ src/
│  ├─ app/
│  │  ├─ api/inquiries/route.ts
│  │  ├─ about/
│  │  ├─ technology/
│  │  ├─ projects/
│  │  ├─ consulting/
│  │  ├─ promotion/
│  │  ├─ locations/
│  │  ├─ contact/
│  │  ├─ layout.tsx
│  │  └─ page.tsx
│  ├─ components/
│  ├─ content/
│  ├─ db/
│  ├─ lib/
│  ├─ styles/
│  └─ types/
├─ tests/
├─ package.json
└─ README.md
```

## 6. 명시적으로 제외한 선택지

- 순수 정적 HTML을 최종 구조로 유지하지 않는다.
- 별도 Express/NestJS 백엔드를 만들지 않는다.
- MVP에서 CMS, 관리자 로그인, 문의 관리 대시보드를 만들지 않는다.
- 확정된 번역 콘텐츠와 URL 정책 없이 형식적인 언어 스위처를 제공하지 않는다.
- 시크릿, 개인정보, 문의 원문을 클라이언트 번들이나 분석 이벤트에 포함하지 않는다.

## 7. 변경 절차

이 결정을 바꾸려면 새로운 ADR에서 변경 이유, 마이그레이션 비용, 보안·운영 영향을 기록한다. 다른 문서와 충돌할 경우 이 문서를 기술 구현의 기준으로 삼는다.

배포 환경별 역할과 전환 기준은 `deployment_strategy.md`를 따른다.
