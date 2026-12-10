# SCHEMA CHANGELOG

## 0.3.1 — 2026-12-10
- workflows/review.md 신설: 적재 후 검증 절차. 1단계 기계 검증(tools/verify_wiki.py), 2단계 콘텐츠 검증(일치, 근거 없는 생성, 누락, 액션 추적).
- workflows/ingest.md 4장: 마무리 단계에 review.md 검증을 추가. 기계 검증 ERROR와 콘텐츠 검증 "오류"는 이번 ingest에서 만든 페이지 안에서 고치고 다시 확인한다.
- 위키 페이지 형식은 바뀌지 않았다 (패치 버전).
- 이유: 적재 결과를 기계·LLM 두 측면으로 검증하기 위해 (사용자 요청).

## 0.3.0 — 2026-12-10
- wiki-model.md 2.1장 신설: 회의·결정·액션 페이지는 만든 뒤 고치지 않는다. status는 만든 시점의 값이다. 이후 변화는 새 회의 페이지, 새 결정의 supersedes, 주제 페이지에만 기록한다. superseded_by 필드는 폐지했다.
- wiki-model.md 템플릿: 회의 페이지에 "기존 액션 상태 변화" 줄과 "## 기타" 섹션(홀드된 기존 액션)을 추가했다. 결정은 "대체한 결정", 액션은 "기록"으로 섹션 이름을 바꿨다.
- ingest.md 2장 2·3번, raw-reading.md 4장, query.md 4번, lint.md를 위 규칙에 맞췄다.
- 이유: 히스토리 관리를 위해 과거 상태를 보존한다 (사용자 결정).

## 0.2.0 — 2026-12-10
- workflows/ingest.md: 사전 점검 1·2번(위치, 커밋)에 걸리면 중단하지 않고 governance/RAW.md 2.5(AI의 반입 대행)를 따르도록 변경. 확정 후 새 경로로 다시 점검한다.
- 이유: RAW.md에 반입 대행 규칙이 추가되었고(커밋 50a8737), "커밋은 사용자가 한다"는 기존 문구가 그 규칙과 충돌했다.

## 0.1.0 — 2026-12-10 (초안, 사용자 승인 대기)
- 최초 작성. Karpathy LLM Wiki 패턴(ingest / query / lint, index·log)을 회의록에 맞춰 적용.
- raw-reading.md: 회의록 해석 규칙
- wiki-model.md: 위키 페이지 유형, frontmatter, ID, 출처·링크 표기
- workflows/: ingest, query, lint, rebuild 절차
