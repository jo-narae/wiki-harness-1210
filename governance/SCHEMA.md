# governance/SCHEMA.md — SCHEMA 관리 문서

> [SSOT.md](../SSOT.md)가 지정한 SCHEMA의 관리 규칙.
> 표기: "(제안)"이 붙은 항목은 아직 확정되지 않았다.

## 1. 범위
SCHEMA는 `schema/` 아래의 문서이며 다음을 정의한다.
- RAW 회의록을 읽고 해석하는 방법
- 파생물(위키)의 페이지 유형, 템플릿, 출처 표기 방식
- 작업 절차 (ingest, query, lint, rebuild 등)

SCHEMA는 규칙만 담는다. 특정 회의의 사실을 담지 않는다.

## 2. 구성 (제안)
```
schema/
  VERSION          현재 schema 버전 (예: 1.0.0)
  CHANGELOG.md     버전별 변경 내역
  raw-reading.md   회의록 해석 규칙 (파일명 미정)
  wiki-model.md    위키 페이지 유형, 템플릿, 출처 표기
  workflows/       작업 절차 (ingest.md, query.md, lint.md, rebuild.md …)
```

## 3. 변경 절차
- 변경은 [GIT 정책](../policy/git.md)에 따라 기록한다.
- (제안) 변경할 때는 다음을 함께 처리한다.
  1. `VERSION` 갱신
  2. `CHANGELOG.md`에 변경 내용과 이유 기록
  3. 사용자 승인

## 4. 미결 사항
| 항목 | 현재 상태 |
|---|---|
| 구성과 파일명 | 제안 단계 (2장) |
| 변경 승인 절차 | 제안: VERSION, CHANGELOG 갱신 + 사용자 승인 |
