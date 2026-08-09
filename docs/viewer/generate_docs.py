from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[2]
VIEWER = ROOT / "docs" / "viewer"
OUTPUT = VIEWER / "generated"
EXCLUDED_PARTS = {".git", "node_modules", "tmp", "generated"}


BEGINNER_GUIDES: dict[str, tuple[str, str, str, str]] = {
    "README.md": (
        "프로젝트 안내 데스크",
        "처음 프로젝트를 열었을 때 전체 목적과 주요 문서 위치를 빠르게 파악하는 문서입니다.",
        "프로젝트에 처음 들어왔거나 실행·배포 문서를 어디서 찾아야 할지 모를 때 봅니다.",
        "현재 프로젝트 소개와 연결 문서가 실제 상태와 맞는지만 확인하면 됩니다.",
    ),
    "docs/architecture/considerations.md": (
        "기술을 선택할 때 따져볼 조건",
        "보안, 비용, 유지보수, 성능처럼 기술 결정을 내리기 전에 놓치면 안 되는 조건을 모은 문서입니다.",
        "새 서비스나 라이브러리를 도입하거나 기술 선택을 다시 검토할 때 봅니다.",
        "개발 용어를 전부 이해하기보다, 선택에 따른 비용과 위험이 설명돼 있는지 확인하면 됩니다.",
    ),
    "docs/architecture/deployment_strategy.md": (
        "사이트를 인터넷에 올리는 방법",
        "검토용 사이트와 실제 운영 사이트를 어디에, 어떤 순서로 배포할지 정한 문서입니다.",
        "GitHub Pages, Vercel, 도메인 또는 운영 배포를 다룰 때 봅니다.",
        "지금 올리는 곳이 검토용인지 실제 운영용인지, 실패했을 때 되돌릴 방법이 있는지 확인합니다.",
    ),
    "docs/architecture/process.md": (
        "화면·콘텐츠·문의 데이터가 움직이는 길",
        "사용자가 페이지를 보고 문의를 제출할 때 각 시스템이 어떤 일을 맡는지 설명합니다.",
        "문의 폼, 데이터 저장, 알림, 콘텐츠 관리 기능을 개발할 때 봅니다.",
        "개인정보가 공개 화면에 섞이지 않는지와 문의가 어디에 저장되는지만 우선 확인하면 됩니다.",
    ),
    "docs/architecture/technology_stack.md": (
        "프로젝트에서 쓰기로 한 기술 목록",
        "Next.js, TypeScript, 데이터베이스 등 프로젝트의 공식 개발 도구와 선택 이유를 정한 문서입니다.",
        "새 개발을 시작하거나 다른 도구를 추가·교체하려 할 때 봅니다.",
        "Codex가 이 문서와 다른 기술을 임의로 쓰지 않는지 확인하면 됩니다.",
    ),
    "docs/content/content_source_and_approval_registry.md": (
        "웹사이트 정보의 근거와 공개 허가표",
        "회사명, 수치, 인물, 프로젝트와 이미지가 어디에서 왔고 공개해도 되는지 관리합니다.",
        "화면 문구를 확정하거나 샘플 콘텐츠를 실제 정보로 바꾸기 전에 봅니다.",
        "`확정`되지 않은 정보가 공식 콘텐츠처럼 공개되지 않는지 확인하면 됩니다.",
    ),
    "docs/design/design_system.md": (
        "사이트의 공통 디자인 규칙",
        "색상, 글자, 여백, 버튼, 카드, 폼과 모바일 변화가 페이지마다 같도록 기준을 정합니다.",
        "홈과 프로젝트 상세를 디자인하거나 공통 CSS를 수정하기 전에 봅니다.",
        "현재 사용값과 최종 승인값을 구분하고 상태별 디자인이 빠지지 않았는지 확인합니다.",
    ),
    "docs/operations/action_guideline.md": (
        "개발 작업의 표준 순서",
        "한 작업을 시작하고 구현하고 검사하고 문서에 반영하는 반복 절차를 정한 문서입니다.",
        "Codex에게 실제 코드 변경을 요청하기 전과 작업 완료 보고를 검수할 때 봅니다.",
        "범위 설명, 변경, 테스트, 문서 갱신이 빠짐없이 이루어졌는지 확인합니다.",
    ),
    "docs/operations/user_collaboration_and_review_guide.md": (
        "사용자를 위한 Codex 사용 설명서",
        "Codex에게 안전하게 지시하고 결과를 확인하며 실수를 수정 요청하는 방법을 정리한 문서입니다.",
        "무엇을 어떻게 요청해야 할지 모르거나 작업이 의도와 다르게 진행될 때 봅니다.",
        "문서 안의 짧은 명령문을 그대로 복사해 사용해도 됩니다.",
    ),
    "docs/operations/work_instruction.md": (
        "상황별 개발 도구 사용 안내",
        "GitHub Education 혜택을 포함해 어떤 도구를 언제, 왜 사용할지 설명하는 문서입니다.",
        "새 도구를 설치하거나 유료·무료 서비스를 선택하려 할 때 봅니다.",
        "무료 기간 종료 후 비용과 실제 필요성이 확인됐는지 살펴보면 됩니다.",
    ),
    "docs/prompts/ai_system_prompt.md": (
        "AI가 지켜야 할 프로젝트 작업 원칙",
        "AI가 이 프로젝트에서 어떤 역할과 기준으로 행동해야 하는지 적은 지침입니다.",
        "AI의 결과가 프로젝트 방향과 반복해서 어긋날 때 참고합니다.",
        "사용자가 매번 읽을 필요는 없으며, 프로젝트 정책과 충돌하는 지시가 없는지만 확인하면 됩니다.",
    ),
    "docs/prompts/rules.md": (
        "AI 작업의 세부 금지·허용 규칙",
        "파일 수정, 검증, 보안과 같은 세부 작업 규칙을 모은 문서입니다.",
        "AI가 요청하지 않은 파일을 바꾸거나 검증 없이 완료했다고 할 때 확인합니다.",
        "사용자 변경 보호, 근거 확인과 테스트 규칙이 지켜지는지 보면 됩니다.",
    ),
    "docs/review/company_profile_html_content_review.md": (
        "회사소개서와 현재 화면의 비교 보고서",
        "회사소개서 내용이 각 HTML에 얼마나 반영됐고 무엇이 충돌하거나 부족한지 분석한 기록입니다.",
        "페이지 콘텐츠를 확정하거나 잘못된 회사 정보와 샘플을 찾을 때 봅니다.",
        "이 문서는 분석 근거이며 현재 정책 자체는 아닙니다. 확정·임시·보류 구분을 확인합니다.",
    ),
    "docs/review/document_role_definition_report.md": (
        "각 문서의 담당 업무를 정한 문서 지도",
        "문서마다 어떤 질문에 답해야 하고 어떤 내용을 넣지 않아야 하는지 정의합니다.",
        "두 문서의 내용이 겹치거나 어느 문서를 믿어야 할지 모를 때 봅니다.",
        "같은 질문의 기준 문서가 하나인지 확인하는 데 사용합니다.",
    ),
    "docs/review/md_document_review.md": (
        "Markdown 문서 정리 당시의 점검 기록",
        "기존 문서의 중복, 모호함과 충돌을 검토한 결과를 남긴 보고서입니다.",
        "왜 특정 문서가 수정됐는지 과거 판단 근거를 확인할 때 봅니다.",
        "현재 작업 상태를 판단하는 체크리스트로 사용하지 않습니다.",
    ),
    "docs/review/project_analysis_report.md": (
        "초기 프로젝트 전체 분석 보고서",
        "처음 저장소와 화면을 조사했을 때 확인된 구조, 장점, 문제와 제안을 기록한 문서입니다.",
        "프로젝트 초기 상태와 현재 상태를 비교하거나 과거 문제의 배경을 볼 때 사용합니다.",
        "현재 구현 여부는 이 보고서가 아니라 현재 구현 상태 문서에서 확인합니다.",
    ),
    "docs/spec/current_implementation_status.md": (
        "현재 실제로 되는 것과 안 되는 것",
        "화면에 보이는 시안과 실제로 작동하는 기능을 구분하고 MVP 완료 조건을 기록합니다.",
        "어떤 기능이 이미 완성됐는지 또는 아직 샘플인지 확인할 때 봅니다.",
        "버튼이 보인다는 이유만으로 완료 처리되지 않았는지 확인하면 됩니다.",
    ),
    "docs/spec/functional_specification_document.md": (
        "화면별 기능 설명서",
        "사용자가 각 페이지에서 무엇을 보고 누르고 입력하며 어떤 결과를 받아야 하는지 정합니다.",
        "새 페이지나 검색·필터·폼 같은 기능을 디자인하고 개발하기 전에 봅니다.",
        "일반·오류·빈 화면·완료 상태까지 정의돼 있는지 확인하면 됩니다.",
    ),
    "docs/spec/site_map.md": (
        "전체 메뉴와 페이지 주소 지도",
        "사이트 메뉴 구조, 페이지 관계와 공식 URL을 한곳에서 관리합니다.",
        "페이지를 추가·삭제하거나 메뉴와 링크를 바꾸려 할 때 봅니다.",
        "화면의 메뉴와 실제 URL이 이 문서와 같은지 확인합니다.",
    ),
    "docs/strategy/project_direction_design.md": (
        "프로젝트의 목적과 방향",
        "누구를 위한 사이트인지, 무엇을 달성해야 하는지와 하지 않을 범위를 정합니다.",
        "새 기능이나 디자인 방향이 프로젝트에 필요한지 판단할 때 가장 먼저 봅니다.",
        "새 요청이 고객 상담과 회사 신뢰라는 목표에 도움이 되는지 확인합니다.",
    ),
    "docs/strategy/roadmap_guide.md": (
        "개발 단계의 큰 순서",
        "기획부터 디자인, 구현, 기능 연결, 검증과 배포까지 큰 마일스톤을 설명합니다.",
        "현재 단계 다음에 어떤 종류의 작업이 이어지는지 확인할 때 봅니다.",
        "세부 진행률이 아니라 단계의 목표와 통과 조건만 확인합니다.",
    ),
    "docs/tasks/content_first_development_checklist.md": (
        "콘텐츠와 개발을 병행하는 세부 실행안",
        "회사 정보 확인을 기다리는 동안 홈과 프로젝트 상세부터 진행하는 순서를 풀어서 설명합니다.",
        "지금 논의 중인 콘텐츠 우선 작업의 세부 절차를 이해할 때 봅니다.",
        "이 문서는 실행 방법만 설명하며 실제 완료·진행 상태는 `todo-list.md`에서 확인합니다.",
    ),
    "docs/tasks/todo-list.md": (
        "현재 작업의 공식 체크리스트",
        "완료, 진행 중, 아직 하지 않은 작업을 실제 상태에 맞춰 관리하는 문서입니다.",
        "무엇을 먼저 해야 할지 또는 작업이 어디까지 끝났는지 확인할 때 봅니다.",
        "코드와 화면의 증거가 있을 때만 완료 체크됐는지 확인합니다.",
    ),
    "원본/README.md": (
        "초기 README 원본",
        "현재 문서가 수정되기 전 프로젝트 입구 문서의 원래 내용을 보존한 참고 자료입니다.",
        "현재 README에서 중요한 설명이 사라졌는지 비교할 때만 봅니다.",
        "현재 기준으로 사용하지 말고 루트의 `README.md`를 우선합니다.",
    ),
    "원본/ai_system_prompt.md": (
        "초기 AI 지침 원본",
        "현재 AI 지침으로 정리되기 전의 원래 요구를 보존한 비교 자료입니다.",
        "현재 AI 지침에서 원래 의도가 누락됐는지 확인할 때 봅니다.",
        "현재 작업 지시의 기준은 `docs/prompts` 문서입니다.",
    ),
    "원본/considerations.md": (
        "초기 기술 고려사항 원본",
        "기술 선택 조건이 수정되기 전 원래 내용을 보존한 자료입니다.",
        "현재 고려사항에서 중요한 위험이 삭제됐는지 비교할 때 봅니다.",
        "현재 기술 판단은 `docs/architecture/considerations.md`를 따릅니다.",
    ),
    "원본/functional_specification_document.md": (
        "초기 기능 명세 원본",
        "화면과 기능 요구사항이 정리되기 전 원래 명세를 보존한 자료입니다.",
        "현재 기능 명세에서 요구가 빠졌는지 비교할 때 봅니다.",
        "실제 구현 기준은 `docs/spec/functional_specification_document.md`입니다.",
    ),
    "원본/process.md": (
        "초기 시스템 프로세스 원본",
        "현재 아키텍처 문서로 정리되기 전 데이터와 시스템 흐름을 보존한 자료입니다.",
        "현재 프로세스에서 원래 흐름이 누락됐는지 비교할 때 봅니다.",
        "실제 개발 기준은 `docs/architecture/process.md`입니다.",
    ),
    "원본/project_direction_design.md": (
        "초기 프로젝트 방향 원본",
        "프로젝트 목적과 범위가 변경되기 전 최초 방향을 보존한 자료입니다.",
        "프로젝트 방향이 왜 바뀌었는지 비교할 때 봅니다.",
        "현재 방향은 `docs/strategy/project_direction_design.md`를 따릅니다.",
    ),
    "원본/roadmap_guide.md": (
        "초기 개발 로드맵 원본",
        "현재 단계 구조로 정리되기 전 최초 실행 순서를 보존한 자료입니다.",
        "현재 로드맵에서 원래 중요한 단계가 사라졌는지 비교할 때 봅니다.",
        "현재 단계 기준은 `docs/strategy/roadmap_guide.md`입니다.",
    ),
    "원본/todo-list.md": (
        "초기 할 일 목록 원본",
        "현재 체크리스트로 정리되기 전 최초 작업 목록을 보존한 자료입니다.",
        "원래 요청했던 작업이 현재 목록에서 누락됐는지 비교할 때 봅니다.",
        "현재 진행 상태 판단에는 `docs/tasks/todo-list.md`만 사용합니다.",
    ),
    "원본/work_instruction.md": (
        "초기 도구 활용 지침 원본",
        "GitHub Education 서비스를 활용하려던 최초 목적과 도구 목록을 보존한 자료입니다.",
        "현재 도구 지침이 최초 목적을 제대로 유지하는지 비교할 때 봅니다.",
        "현재 도구 선택은 `docs/operations/work_instruction.md`를 따릅니다.",
    ),
}


def inline_markdown(value: str) -> str:
    code_tokens: list[str] = []

    def save_code(match: re.Match[str]) -> str:
        code_tokens.append(f"<code>{html.escape(match.group(1))}</code>")
        return f"\x00CODE{len(code_tokens) - 1}\x00"

    value = re.sub(r"`([^`]+)`", save_code, value)
    value = html.escape(value, quote=False)
    value = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: make_link(m.group(1), m.group(2)),
        value,
    )
    value = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", value)
    value = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", value)
    for index, token in enumerate(code_tokens):
        value = value.replace(f"\x00CODE{index}\x00", token)
    return value


def make_link(label: str, href: str) -> str:
    decoded = html.unescape(href.strip())
    if decoded.lower().endswith(".md") or ".md#" in decoded.lower():
        decoded = re.sub(r"\.md(?=($|#))", ".html", decoded, flags=re.IGNORECASE)
    external = bool(re.match(r"^(https?:|mailto:|tel:)", decoded, re.IGNORECASE))
    attrs = ' target="_blank" rel="noreferrer"' if external else ""
    return f'<a href="{html.escape(decoded, quote=True)}"{attrs}>{label}</a>'


def is_table_separator(value: str) -> bool:
    cells = [cell.strip() for cell in value.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def markdown_to_html(source: str) -> tuple[str, str]:
    lines = source.splitlines()
    output: list[str] = []
    title = "문서"
    toc: list[tuple[int, str, str]] = []
    index = 0
    list_tag: str | None = None
    in_code = False
    code_language = ""
    code_lines: list[str] = []

    def close_list() -> None:
        nonlocal list_tag
        if list_tag:
            output.append(f"</{list_tag}>")
            list_tag = None

    while index < len(lines):
        line = lines[index]

        fence = re.match(r"^```\s*([^`]*)$", line)
        if fence:
            if not in_code:
                close_list()
                in_code = True
                code_language = fence.group(1).strip()
                code_lines = []
            else:
                language_label = (
                    f'<span class="code-language">{html.escape(code_language)}</span>'
                    if code_language
                    else ""
                )
                output.append(
                    f'<div class="code-block">{language_label}<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre></div>'
                )
                in_code = False
            index += 1
            continue

        if in_code:
            code_lines.append(line)
            index += 1
            continue

        if not line.strip():
            close_list()
            index += 1
            continue

        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            close_list()
            level = len(heading.group(1))
            heading_text = heading.group(2).strip()
            if level == 1 and title == "문서":
                title = re.sub(r"[`*_~]", "", heading_text)
            slug = f"section-{len(toc) + 1}"
            toc.append((level, heading_text, slug))
            output.append(
                f'<h{level} id="{slug}">{inline_markdown(heading_text)}</h{level}>'
            )
            index += 1
            continue

        if line.startswith(">"):
            close_list()
            quote_lines: list[str] = []
            while index < len(lines) and lines[index].startswith(">"):
                quote_lines.append(lines[index].lstrip("> "))
                index += 1
            output.append(
                "<blockquote>"
                + "<br>".join(inline_markdown(item) for item in quote_lines)
                + "</blockquote>"
            )
            continue

        if "|" in line and index + 1 < len(lines) and is_table_separator(lines[index + 1]):
            close_list()
            headers = [cell.strip() for cell in line.strip().strip("|").split("|")]
            index += 2
            rows: list[list[str]] = []
            while index < len(lines) and lines[index].strip() and "|" in lines[index]:
                rows.append(
                    [cell.strip() for cell in lines[index].strip().strip("|").split("|")]
                )
                index += 1
            output.append('<div class="table-wrap"><table><thead><tr>')
            output.extend(f"<th>{inline_markdown(cell)}</th>" for cell in headers)
            output.append("</tr></thead><tbody>")
            for row in rows:
                output.append("<tr>")
                for cell_index in range(len(headers)):
                    cell = row[cell_index] if cell_index < len(row) else ""
                    output.append(f"<td>{inline_markdown(cell)}</td>")
                output.append("</tr>")
            output.append("</tbody></table></div>")
            continue

        list_match = re.match(r"^\s*([-*+] |\d+\. )(.*)$", line)
        if list_match:
            marker = list_match.group(1).strip()
            wanted_tag = "ol" if marker[0].isdigit() else "ul"
            if list_tag != wanted_tag:
                close_list()
                output.append(f"<{wanted_tag}>")
                list_tag = wanted_tag
            item = list_match.group(2)
            checkbox = re.match(r"^\[([ xX~])\]\s*(.*)$", item)
            if checkbox:
                state = checkbox.group(1).lower()
                state_class = "done" if state == "x" else "partial" if state == "~" else "open"
                mark = "✓" if state == "x" else "◐" if state == "~" else ""
                output.append(
                    f'<li class="task task--{state_class}"><span class="task-box" aria-hidden="true">{mark}</span>{inline_markdown(checkbox.group(2))}</li>'
                )
            else:
                output.append(f"<li>{inline_markdown(item)}</li>")
            index += 1
            continue

        close_list()
        paragraph = [line.strip()]
        index += 1
        while index < len(lines):
            upcoming = lines[index]
            if not upcoming.strip():
                break
            if re.match(r"^(#{1,6})\s+|^>|^```|^\s*([-*+] |\d+\. )", upcoming):
                break
            if "|" in upcoming and index + 1 < len(lines) and is_table_separator(lines[index + 1]):
                break
            paragraph.append(upcoming.strip())
            index += 1
        output.append(f"<p>{inline_markdown(' '.join(paragraph))}</p>")

    close_list()
    if in_code:
        output.append(f"<pre><code>{html.escape(chr(10).join(code_lines))}</code></pre>")

    toc_html = "".join(
        f'<a class="toc-level-{level}" href="#{slug}">{inline_markdown(text)}</a>'
        for level, text, slug in toc
        if level in (2, 3)
    )
    toc_block = (
        f'<details class="document-toc"><summary>이 문서의 목차</summary><nav>{toc_html}</nav></details>'
        if toc_html
        else ""
    )
    return title, toc_block + "".join(output)


DOCUMENT_CSS = """
:root{--ink:#20242a;--muted:#67707b;--line:#dfe3e8;--soft:#f4f6f8;--brand:#173f5f;--link:#1769aa;--paper:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font-family:Pretendard,"Noto Sans KR","Malgun Gothic",Arial,sans-serif;font-size:15px;line-height:1.75;word-break:keep-all}.document{max-width:980px;margin:0 auto;padding:54px 56px 100px}.source-path{display:block;margin-bottom:10px;color:var(--muted);font-family:Consolas,monospace;font-size:11px;word-break:break-all}.document h1{margin:0 0 26px;font-size:30px;line-height:1.35;letter-spacing:-.025em}.document h2{margin:48px 0 15px;padding-bottom:8px;border-bottom:1px solid var(--line);font-size:22px;line-height:1.4}.document h3{margin:32px 0 10px;font-size:17px;color:var(--brand)}.document h4,.document h5,.document h6{margin:25px 0 8px;font-size:15px}.document p{margin:8px 0 16px}.document a{color:var(--link);text-underline-offset:2px}.document strong{font-weight:750}.document code{padding:2px 5px;border-radius:4px;background:#edf0f3;font-family:Consolas,monospace;font-size:.9em;word-break:break-word}.document blockquote{margin:18px 0 28px;padding:14px 18px;border-left:4px solid var(--brand);background:var(--soft);color:#4f5863}.document ul,.document ol{margin:10px 0 20px;padding-left:25px}.document li{margin:5px 0}.table-wrap{margin:18px 0 30px;overflow-x:auto;border:1px solid var(--line);border-radius:7px}table{width:100%;border-collapse:collapse;font-size:12px;line-height:1.55}th,td{padding:10px 12px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th:last-child,td:last-child{border-right:0}tr:last-child td{border-bottom:0}thead th{background:#e9edf1;color:#343a42}tbody tr:nth-child(even){background:#fafbfc}.code-block{position:relative;margin:18px 0 25px}.code-language{position:absolute;right:11px;top:8px;color:#aeb8c4;font-size:10px;text-transform:uppercase}.code-block pre,pre{overflow:auto;margin:0;padding:18px;border-radius:7px;background:#20262e;color:#e9eef5;line-height:1.55}.code-block pre code,pre code{padding:0;background:transparent;color:inherit}.document-toc{margin:0 0 34px;border:1px solid var(--line);border-radius:7px;background:var(--soft)}.document-toc summary{cursor:pointer;padding:12px 15px;font-weight:700}.document-toc nav{display:grid;gap:5px;padding:0 15px 15px}.document-toc a{text-decoration:none}.toc-level-3{padding-left:16px;font-size:13px}.task{display:flex;align-items:flex-start;gap:8px;list-style:none;margin-left:-23px}.task-box{display:inline-grid;place-items:center;flex:0 0 17px;height:17px;margin-top:4px;border:1px solid #9da7b2;border-radius:3px;font-size:11px;line-height:1}.task--done .task-box{border-color:#287a55;background:#287a55;color:#fff}.task--partial .task-box{border-color:#b07616;background:#fff4d8;color:#8a5a0d}.beginner-guide{margin:0 0 38px;padding:20px 21px;border:1px solid #cfdce7;border-radius:9px;background:#f3f8fc}.beginner-guide__label{margin:0 0 4px;color:#1769aa;font-size:10px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}.beginner-guide h2{margin:0 0 14px;padding:0;border:0;color:#173f5f;font-size:19px}.guide-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}.guide-item{padding:12px 13px;border-radius:6px;background:#fff}.guide-item strong{display:block;margin-bottom:3px;color:#38434d;font-size:11px}.guide-item p{margin:0;color:#505b66;font-size:12px;line-height:1.6}.original-notice{margin:0 0 12px;padding:9px 11px;border-radius:5px;background:#fff0d9;color:#7a4c08;font-size:12px;font-weight:700}@media(max-width:700px){body{font-size:14px}.document{padding:32px 20px 70px}.document h1{font-size:24px}.document h2{font-size:19px;margin-top:38px}table{min-width:680px}.guide-grid{grid-template-columns:1fr}}@media print{@page{size:A4;margin:17mm 15mm}.document{max-width:none;padding:0}.document-toc{break-after:page}.document h2,.document h3{break-after:avoid}.table-wrap{overflow:visible;break-inside:avoid}table{font-size:8pt}a{color:inherit}.source-path{color:#555}.beginner-guide{break-inside:avoid}}
"""


VIEWER_CSS = """
:root{--nav:#18212b;--nav2:#22303d;--navText:#eef3f7;--navMuted:#a9b6c2;--accent:#62a9e6;--line:#dce2e7;--bg:#f2f4f6;--paper:#fff}*{box-sizing:border-box}html,body{height:100%}body{margin:0;overflow:hidden;background:var(--bg);font-family:Pretendard,"Noto Sans KR","Malgun Gothic",Arial,sans-serif;color:#20252b}.app{display:grid;grid-template-columns:310px minmax(0,1fr);height:100vh}.sidebar{display:flex;min-height:0;flex-direction:column;background:var(--nav);color:var(--navText);border-right:1px solid #0f171f}.sidebar-header{padding:22px 18px 16px;border-bottom:1px solid rgba(255,255,255,.1)}.eyebrow{margin:0 0 5px;color:var(--accent);font-size:11px;font-weight:800;letter-spacing:.11em;text-transform:uppercase}.sidebar h1{margin:0;font-size:20px;line-height:1.35}.summary{margin:7px 0 14px;color:var(--navMuted);font-size:12px;line-height:1.55}.search{width:100%;border:1px solid rgba(255,255,255,.14);border-radius:7px;background:rgba(255,255,255,.08);color:#fff;padding:10px 11px;outline:none}.search:focus{border-color:var(--accent);box-shadow:0 0 0 3px rgba(98,169,230,.18)}.search::placeholder{color:#a7b3be}.nav-scroll{overflow:auto;padding:10px 10px 24px}.group{margin:10px 0 18px}.group-title{display:flex;align-items:center;justify-content:space-between;margin:0 8px 7px;color:var(--navMuted);font-size:10px;font-weight:800;letter-spacing:.09em;text-transform:uppercase}.group-title span{padding:1px 6px;border-radius:20px;background:rgba(255,255,255,.09);letter-spacing:0}.doc-button{display:block;width:100%;margin:2px 0;padding:9px 10px;border:0;border-radius:6px;background:transparent;color:#dce5ec;text-align:left;cursor:pointer}.doc-button:hover{background:rgba(255,255,255,.08)}.doc-button.is-active{background:var(--accent);color:#0e273b}.doc-title{display:block;overflow:hidden;font-size:12px;font-weight:700;text-overflow:ellipsis;white-space:nowrap}.doc-path{display:block;overflow:hidden;margin-top:2px;color:var(--navMuted);font-family:Consolas,monospace;font-size:9px;text-overflow:ellipsis;white-space:nowrap}.doc-button.is-active .doc-path{color:#234c69}.empty{display:none;padding:24px 10px;color:var(--navMuted);font-size:12px;text-align:center}.content{display:grid;grid-template-rows:52px minmax(0,1fr);min-width:0}.toolbar{display:flex;align-items:center;gap:10px;padding:0 17px;border-bottom:1px solid var(--line);background:var(--paper)}.menu-button{display:none;border:1px solid var(--line);border-radius:6px;background:#fff;padding:7px 9px}.current{min-width:0}.current-title{display:block;overflow:hidden;font-size:13px;font-weight:750;text-overflow:ellipsis;white-space:nowrap}.current-path{display:block;overflow:hidden;color:#6b747e;font-family:Consolas,monospace;font-size:9px;text-overflow:ellipsis;white-space:nowrap}.open-button{margin-left:auto;border:1px solid var(--line);border-radius:6px;background:#fff;color:#38414a;padding:7px 10px;text-decoration:none;font-size:11px}.frame{width:100%;height:100%;border:0;background:#fff}.sidebar-backdrop{display:none}@media(max-width:820px){.app{grid-template-columns:1fr}.sidebar{position:fixed;z-index:20;inset:0 auto 0 0;width:min(320px,86vw);transform:translateX(-102%);transition:transform .2s ease}.app.nav-open .sidebar{transform:translateX(0)}.sidebar-backdrop{position:fixed;z-index:15;inset:0;background:rgba(0,0,0,.45)}.app.nav-open .sidebar-backdrop{display:block}.menu-button{display:inline-block}.content{grid-column:1}.toolbar{padding:0 12px}}
"""


def beginner_guide(source_path: str) -> str:
    heading, description, timing, user_check = BEGINNER_GUIDES[source_path]
    original_notice = (
        '<p class="original-notice">주의: 이 문서는 과거 원본을 보존한 비교 자료이며 현재 작업 기준이 아닙니다.</p>'
        if source_path.startswith("원본/")
        else ""
    )
    return f"""<aside class="beginner-guide" aria-label="개발 초보자를 위한 문서 설명">
      <p class="beginner-guide__label">쉽게 보기</p>
      <h2>{html.escape(heading)}</h2>
      {original_notice}
      <div class="guide-grid">
        <div class="guide-item"><strong>이 문서는 무엇인가요?</strong><p>{html.escape(description)}</p></div>
        <div class="guide-item"><strong>언제 보면 되나요?</strong><p>{html.escape(timing)}</p></div>
        <div class="guide-item"><strong>사용자는 무엇을 확인하나요?</strong><p>{html.escape(user_check)}</p></div>
        <div class="guide-item"><strong>원문과의 관계</strong><p>아래 원문은 수정하지 않았으며, 이 설명 상자만 HTML 변환본에 추가했습니다.</p></div>
      </div>
    </aside>"""


def document_shell(title: str, source_path: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{html.escape(title)} — 문서 뷰어</title>
  <style>{DOCUMENT_CSS}</style>
</head>
<body>
  <main class="document">
    <span class="source-path">SOURCE · {html.escape(source_path)}</span>
    {beginner_guide(source_path)}
    {body}
  </main>
</body>
</html>"""


def viewer_shell(documents: list[dict[str, str]]) -> str:
    data = json.dumps(documents, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>TAESUNG SNI 프로젝트 문서 뷰어</title>
  <meta name="description" content="프로젝트 Markdown 문서를 한 화면에서 확인하는 문서 뷰어">
  <style>{VIEWER_CSS}</style>
</head>
<body>
  <div class="app" id="app">
    <aside class="sidebar" aria-label="문서 목록">
      <header class="sidebar-header">
        <p class="eyebrow">Project Documents</p>
        <h1>문서 뷰어</h1>
        <p class="summary">현재 기준 문서와 원본 참고 문서를 구분해 확인합니다.</p>
        <input class="search" id="search" type="search" placeholder="제목 또는 경로 검색" aria-label="문서 검색">
      </header>
      <nav class="nav-scroll" id="document-list"></nav>
    </aside>
    <button class="sidebar-backdrop" id="backdrop" aria-label="문서 목록 닫기"></button>
    <section class="content">
      <header class="toolbar">
        <button class="menu-button" id="menu-button" type="button" aria-expanded="false" aria-controls="document-list">☰ 목록</button>
        <div class="current">
          <strong class="current-title" id="current-title">문서를 선택하세요</strong>
          <span class="current-path" id="current-path"></span>
        </div>
        <a class="open-button" id="open-button" href="#" target="_blank" rel="noreferrer">새 창 ↗</a>
      </header>
      <iframe class="frame" id="document-frame" title="선택한 문서 내용"></iframe>
    </section>
  </div>
  <script>
    const documents = {data};
    const app = document.getElementById('app');
    const list = document.getElementById('document-list');
    const frame = document.getElementById('document-frame');
    const search = document.getElementById('search');
    const currentTitle = document.getElementById('current-title');
    const currentPath = document.getElementById('current-path');
    const openButton = document.getElementById('open-button');
    const menuButton = document.getElementById('menu-button');
    const backdrop = document.getElementById('backdrop');
    let activePath = '';

    function closeNavigation() {{
      app.classList.remove('nav-open');
      menuButton.setAttribute('aria-expanded', 'false');
    }}

    function selectDocument(documentItem, updateHash = true) {{
      activePath = documentItem.path;
      frame.src = documentItem.url;
      currentTitle.textContent = documentItem.title;
      currentPath.textContent = documentItem.path;
      openButton.href = documentItem.url;
      document.querySelectorAll('.doc-button').forEach((button) => {{
        button.classList.toggle('is-active', button.dataset.path === activePath);
      }});
      if (updateHash) history.replaceState(null, '', '#doc=' + encodeURIComponent(documentItem.path));
      closeNavigation();
    }}

    function renderList(query = '') {{
      const normalized = query.trim().toLocaleLowerCase('ko');
      const filtered = documents.filter((item) =>
        (item.title + ' ' + item.path).toLocaleLowerCase('ko').includes(normalized)
      );
      const groups = [
        ['current', '현재 기준 문서'],
        ['original', '원본 참고 문서']
      ];
      list.innerHTML = '';
      groups.forEach(([groupKey, groupLabel]) => {{
        const items = filtered.filter((item) => item.group === groupKey);
        if (!items.length) return;
        const section = document.createElement('section');
        section.className = 'group';
        section.innerHTML = `<h2 class="group-title">${{groupLabel}} <span>${{items.length}}</span></h2>`;
        items.forEach((item) => {{
          const button = document.createElement('button');
          button.className = 'doc-button' + (item.path === activePath ? ' is-active' : '');
          button.type = 'button';
          button.dataset.path = item.path;
          button.innerHTML = `<span class="doc-title"></span><span class="doc-path"></span>`;
          button.querySelector('.doc-title').textContent = item.title;
          button.querySelector('.doc-path').textContent = item.path;
          button.addEventListener('click', () => selectDocument(item));
          section.appendChild(button);
        }});
        list.appendChild(section);
      }});
      if (!filtered.length) list.innerHTML = '<p class="empty" style="display:block">일치하는 문서가 없습니다.</p>';
    }}

    search.addEventListener('input', () => renderList(search.value));
    menuButton.addEventListener('click', () => {{
      const opening = !app.classList.contains('nav-open');
      app.classList.toggle('nav-open', opening);
      menuButton.setAttribute('aria-expanded', String(opening));
    }});
    backdrop.addEventListener('click', closeNavigation);

    const requested = decodeURIComponent((location.hash.match(/#doc=([^&]+)/) || [])[1] || '');
    const initial = documents.find((item) => item.path === requested)
      || documents.find((item) => item.path === 'README.md')
      || documents[0];
    renderList();
    if (initial) selectDocument(initial, false);
  </script>
</body>
</html>"""


def main() -> None:
    markdown_files = sorted(
        path
        for path in ROOT.rglob("*.md")
        if not any(part in EXCLUDED_PARTS for part in path.relative_to(ROOT).parts)
    )
    missing_guides = [
        path.relative_to(ROOT).as_posix()
        for path in markdown_files
        if path.relative_to(ROOT).as_posix() not in BEGINNER_GUIDES
    ]
    if missing_guides:
        raise RuntimeError("Missing beginner guides: " + ", ".join(missing_guides))

    documents: list[dict[str, str]] = []
    for source_path in markdown_files:
        relative = source_path.relative_to(ROOT)
        output_path = (OUTPUT / relative).with_suffix(".html")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        title, body = markdown_to_html(source_path.read_text(encoding="utf-8-sig"))
        output_path.write_text(
            document_shell(title, relative.as_posix(), body), encoding="utf-8"
        )
        documents.append(
            {
                "title": title,
                "path": relative.as_posix(),
                "url": "generated/" + quote(output_path.relative_to(OUTPUT).as_posix()),
                "group": "original" if relative.parts[0] == "원본" else "current",
            }
        )

    VIEWER.mkdir(parents=True, exist_ok=True)
    (VIEWER / "index.html").write_text(viewer_shell(documents), encoding="utf-8")
    print(f"Generated {len(documents)} documents")
    print(VIEWER / "index.html")


if __name__ == "__main__":
    main()
