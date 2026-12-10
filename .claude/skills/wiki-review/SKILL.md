---
name: wiki-review
description: 적재(ingest)·rebuild 이후 위키를 검증한다. 기계 검증(frontmatter, 파일명, 템플릿 구조)과 콘텐츠 검증(회의록과 일치, 근거 없는 생성, 누락, 액션 열림·홀드·조용히 사라짐 추적)을 하고 보고만 한다. "위키 검증", "적재 검증", "리뷰" 요청 시 사용.
argument-hint: [raw/meetings/ 아래 회의록 경로 | 전체]
---

SSOT.md를 읽은 뒤, schema/workflows/review.md의 절차를 그대로 수행한다.

대상: $ARGUMENTS

아무 파일도 수정하지 않는다. 이 파일에는 규칙을 적지 않는다. 규칙은 위 문서에만 있다 (governance/DERIVED.md 2장).
