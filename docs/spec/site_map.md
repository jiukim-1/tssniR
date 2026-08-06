# 웹사이트 사이트맵 및 URL 기준

> 기준일: 2026-08-06  
> 현재 정적 화면 수: 25개
>
> MVP 목표 공개 라우트 템플릿 수: 25개

이 문서는 현재 정적 프로토타입과 Next.js 이관 대상 URL의 단일 기준입니다. 화면이 추가·삭제되면 README, 기능 상태표, 체크리스트보다 먼저 이 문서를 갱신합니다.

## 1. 전환 목표

- 1차 전환: 프로젝트 상담 문의
- 2차 전환: 교육·컨설팅 문의, 자료 요청, 이벤트 신청
- MVP 전까지 실제 전송되지 않는 CTA는 `준비 중` 또는 `프로토타입` 상태를 명시합니다.

## 2. 현재 URL 목록

| 영역 | 화면 | 현재 정적 경로 | Next.js 목표 경로 |
|---|---|---|---|
| 홈 | 홈 | `/index.html` | `/` |
| 회사소개 | CEO 인사말 | `/about/ceo.html` | `/about/ceo` |
| 회사소개 | 비전/미션 | `/about/vision.html` | `/about/vision` |
| 회사소개 | 연혁 | `/about/history.html` | `/about/history` |
| 회사소개 | 인증 및 특허 | `/about/certificates.html` | `/about/certificates` |
| 회사소개 | 조직도 | `/about/organization.html` | `/about/organization` |
| 회사소개 | CI/BI | `/about/ci-bi.html` | `/about/ci-bi` |
| 기술소개 | 스마트 설계 및 가상 건설 | `/technology/smart-engineering.html` | `/technology/smart-engineering` |
| 기술소개 | 스마트 시공 및 현장 솔루션 | `/technology/smart-construction.html` | `/technology/smart-construction` |
| 기술소개 | 통합 데이터 플랫폼 | `/technology/data-platform.html` | `/technology/data-platform` |
| 기술소개 | 혁신 기술 및 연구개발 | `/technology/rd.html` | `/technology/rd` |
| 프로젝트 | 프로젝트 케이스 찾기 | `/projects/cases.html` | `/projects` |
| 프로젝트 | 프로젝트 상세 | `/projects/detail.html` | `/projects/[slug]` |
| 교육/컨설팅 | 교육과정·컨설팅·ATC | `/consulting/education.html` | `/consulting/education` |
| 홍보센터 | 홍보영상 | `/promotion/video.html` | `/promotion/video` |
| 홍보센터 | 뉴스룸 | `/promotion/news.html` | `/promotion/news` |
| 홍보센터 | 뉴스 상세 | `/promotion/news-detail.html` | `/promotion/news/[slug]` |
| 홍보센터 | 이벤트 목록 | `/promotion/event.html` | `/promotion/events` |
| 홍보센터 | 이벤트 캘린더 | `/promotion/event-calendar.html` | `/promotion/events/calendar` |
| 홍보센터 | 이벤트 상세·신청 | `/promotion/event-detail.html` | `/promotion/events/[slug]` |
| 홍보센터 | 캐릭터 | `/promotion/character.html` | `/promotion/character` |
| 오시는 길 | 거점 정보 | `/locations/index.html` | `/locations` |
| 문의 | 문의하기·FAQ | `/contact/index.html` | `/contact` |
| 정책 | 개인정보처리방침 | `/privacy.html` | `/privacy` |
| 정책 | 이용약관 | `/terms.html` | `/terms` |

## 3. 내비게이션 원칙

- 상위 메뉴는 회사소개, 기술소개, 프로젝트, 교육/컨설팅, 홍보센터, 오시는 길, 문의하기로 유지합니다.
- 프로젝트 상세는 목록에서 진입하며 상위 메뉴에 직접 노출하지 않습니다.
- 이벤트 캘린더는 이벤트 목록의 보기 전환으로 제공하며 홍보센터 상위 드롭다운에 별도 항목으로 중복 노출하지 않습니다.
- 뉴스·이벤트 상세는 목록에서 진입하며 상위 메뉴에 직접 노출하지 않습니다.
- 이벤트 신청은 해당 이벤트 상세 화면에서 제공하고 별도 상위 메뉴나 독립 신청 라우트를 만들지 않습니다.
- 개인정보처리방침과 이용약관은 푸터 및 개인정보 동의 영역에서 접근할 수 있어야 합니다.
- 다국어는 한국어 기준 URL과 번역 URL 정책이 확정된 뒤 모든 공개 라우트에 일관되게 적용합니다.

## 4. 이관 원칙

- 기존 `.html` URL이 외부에 공유된 경우 Next.js 배포 시 목표 경로로 영구 리디렉션합니다.
- GitHub Pages 프로토타입 URL은 본개발 검수용 기준 화면으로만 사용합니다.
- 본개발 URL과 metadata는 콘텐츠 데이터의 `slug`, `title`, `description`을 단일 소스로 사용합니다.
- 새 정적 상세·정책 화면을 추가하면 `추가 예정`을 실제 검수 경로로 바꾸고 현재 화면 수를 갱신합니다.
