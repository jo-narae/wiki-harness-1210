# rebuild — 위키 전체 재생성

**wiki = f(RAW, SCHEMA)** 원칙에 따라 위키를 지우고 처음부터 다시 만든다.

## 언제
- schema 버전이 올라갔을 때
- lint에서 위키 오류가 많이 나왔을 때
- RAW에 정정 기록이 추가되었을 때

## 절차
1. **사용자 확인을 받는다.** `wiki/` 내용이 모두 지워진다.
2. `git status --porcelain -- raw/`로 RAW가 모두 커밋되어 있는지 확인한다. 아니면 중단한다.
3. `wiki/`의 내용을 지운다. (`.obsidian/` 등 wiki 밖은 건드리지 않는다)
4. [wiki-model.md](../wiki-model.md)에 따라 빈 위키 골격(index, log, overview, glossary, open-questions, needs-review)을 만든다.
5. `raw/meetings/`의 모든 회의록을 회의 날짜 순으로 정렬한다. 날짜가 같거나 미상이면 경로 순이다.
6. 순서대로 [ingest.md](ingest.md)의 1~3장을 수행한다. 0장(사전 점검)과 4장(마무리)은 회의록마다 하지 않는다.
7. log를 새로 시작하고 `## [오늘 날짜] rebuild | 회의록 N건 | schema <버전>`을 적는다.
8. `python3 tools/lint.py` 실행 후 결과를 보고한다. 위키 커밋은 제안만 한다.

- 현재 버전은 전체 재생성만 지원한다. 부분 재생성은 아직 없다.
