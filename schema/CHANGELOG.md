# SCHEMA CHANGELOG

## 0.2.0 — 2026-12-10
- workflows/ingest.md: 사전 점검 1·2번(위치, 커밋)에 걸리면 중단하지 않고 governance/RAW.md 2.5(AI의 반입 대행)를 따르도록 변경. 확정 후 새 경로로 다시 점검한다.
- 이유: RAW.md에 반입 대행 규칙이 추가되었고(커밋 50a8737), "커밋은 사용자가 한다"는 기존 문구가 그 규칙과 충돌했다.

## 0.1.0 — 2026-12-10 (초안, 사용자 승인 대기)
- 최초 작성. Karpathy LLM Wiki 패턴(ingest / query / lint, index·log)을 회의록에 맞춰 적용.
- raw-reading.md: 회의록 해석 규칙
- wiki-model.md: 위키 페이지 유형, frontmatter, ID, 출처·링크 표기
- workflows/: ingest, query, lint, rebuild 절차
