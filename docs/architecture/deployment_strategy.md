# 배포 환경 전략

> 상태: 확정  
> 기준일: 2026-08-06

## 1. 환경 역할

### GitHub Pages

- 현재 정적 HTML 프로토타입을 공개하고 화면을 검수하는 임시 환경입니다.
- 배포 주소는 `https://jiukim-1.github.io/tssniR/`입니다.
- `main` 브랜치의 저장소 루트를 배포합니다.
- 서버 API, DB 연결, 비공개 환경 변수, 문의 저장 기능을 실행하지 않습니다.

### Vercel Preview

- Next.js 본개발의 Pull Request 및 기능 검수 환경입니다.
- Preview 전용 환경 변수와 데이터베이스를 사용합니다.
- 문의 기능은 실제 담당자에게 운영 알림을 보내지 않도록 분리합니다.

### Vercel Production

- 승인된 본개발 결과의 최종 운영 환경입니다.
- Route Handler, 운영 DB, 오류 추적, 분석, 사용자 도메인을 연결합니다.
- 공개 전 콘텐츠·개인정보·접근성·성능 승인을 통과해야 합니다.

## 2. 전환 기준

다음 조건을 모두 만족하면 공식 공유 URL을 GitHub Pages에서 Vercel Production으로 전환합니다.

1. 홈과 21개 화면의 Next.js 이관 완료
2. 문의 서버 검증·DB 저장·알림·성공/실패 상태 완료
3. 비기능 CTA 제거 또는 실제 경로 연결
4. 페이지별 metadata와 sitemap 완료
5. 모바일·키보드·Lighthouse·E2E 검증 통과
6. 콘텐츠 및 개인정보 문서 승인

## 3. 운영 원칙

- GitHub Pages는 프로토타입이므로 문의와 개인정보를 수집하지 않습니다.
- Vercel Preview와 Production은 서로 다른 DB와 시크릿을 사용합니다.
- `main`의 정적 프로토타입과 Next.js 본개발이 충돌하지 않도록 이관 방식과 브랜치 전략은 Phase 3 시작 전에 확정합니다.
