# TAESUNG S&I Website

TAESUNG S&I의 회사, 기술, 프로젝트, 교육, 홍보 정보를 제공하고 프로젝트 상담으로 연결하는 공식 웹사이트 리뉴얼 프로젝트입니다.

## 현재 상태

- 25개의 정적 HTML 와이어프레임이 메뉴별 폴더와 정책 페이지로 구현되어 있습니다.
- 공통 헤더·푸터, 기본 반응형 레이아웃, 페이지별 콘텐츠 골격이 있습니다.
- 홈, 실제 이미지, 문의·이벤트 신청의 서버 저장, 검색·필터, 전체 본문 번역, SEO, 분석은 아직 완성되지 않았습니다.
- 정적 프로토타입은 [GitHub Pages](https://jiukim-1.github.io/tssniR/)에 배포되어 있습니다.
- 정적 HTML은 참고 원본으로 보존하면서 Next.js 기반 본개발 구조로 단계적으로 이관합니다.

## 확정 기술 스택

Next.js App Router, React, TypeScript, Global CSS/CSS Modules, Zod, Neon PostgreSQL, Drizzle ORM, Vercel, Vitest, Playwright, GitHub Actions를 사용합니다. 상세 결정은 [기술 스택 결정서](docs/architecture/technology_stack.md)를 참고합니다.

## 문서 안내

- [프로젝트 방향성](docs/strategy/project_direction_design.md)
- [기술 스택 결정서](docs/architecture/technology_stack.md)
- [시스템 아키텍처](docs/architecture/process.md)
- [배포 환경 전략](docs/architecture/deployment_strategy.md)
- [화면 및 기능 정의서](docs/spec/functional_specification_document.md)
- [사이트맵 및 URL 기준](docs/spec/site_map.md)
- [현재 구현 상태 및 MVP 완료 기준](docs/spec/current_implementation_status.md)
- [콘텐츠 출처·승인 관리표](docs/content/content_source_and_approval_registry.md)
- [디자인 시스템 기준](docs/design/design_system.md)
- [실행 로드맵](docs/strategy/roadmap_guide.md)
- [실행 체크리스트](docs/tasks/todo-list.md)
- [초보자용 프로젝트 문서 뷰어](docs/viewer/index.html)
- [프로젝트 분석 보고서](docs/review/project_analysis_report.md)

## 현재 와이어프레임 확인

현재 파일은 빌드 과정이 없는 정적 HTML입니다. 루트의 `index.html`을 정적 서버로 열거나 GitHub Pages에서 확인합니다. ES module 기반 본개발이 시작되면 실행 명령을 `package.json`과 함께 이 문서에 추가합니다.

## 개발 기준

- 콘텐츠 우선, 모바일 우선, 접근성 우선으로 구현합니다.
- 기존 페이지를 그대로 복사하지 않고 공통 컴포넌트와 콘텐츠 데이터로 분리합니다.
- 문의 입력은 서버에서 다시 검증하고 시크릿은 환경 변수로 관리합니다.
- Pull Request에서 타입, 린트, 테스트, 빌드를 통과해야 합니다.
