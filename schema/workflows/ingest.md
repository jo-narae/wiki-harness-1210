# ingest — 회의록 1건을 위키에 반영

## 0. 사전 점검 (하나라도 걸리면 중단하고 사용자에게 알린다. 단, 1·2번은 아래 예외를 따른다)
1. 대상 파일이 `raw/meetings/` 아래에 있다.
2. 대상 파일이 git에 커밋되어 있다: `git status --porcelain -- <경로>` 결과가 비어 있어야 한다.
   - 1·2번에 걸리면 중단하지 않는다. [governance/RAW.md](../../governance/RAW.md) 2.5(AI의 반입 대행)를 따라 확정한 뒤, 확정된 경로로 1번부터 다시 점검한다.
   - 사용자가 2.5의 승인을 하지 않으면 중단한다.
3. 이미 반영된 회의록이 아니다: `wiki/meetings/`에 같은 경로의 페이지가 없어야 한다. 다시 반영하려면 rebuild를 쓴다.
4. 대상을 지정하지 않았으면 `python3 tools/lint.py --pending`으로 미반영 목록을 보여주고 사용자에게 고르게 한다.

## 1. 읽기
- [raw-reading.md](../raw-reading.md)에 따라 회의록을 읽는다.
- 이 회의록을 가리키는 `raw/corrections/`의 정정 기록이 있으면 함께 읽는다.
- `wiki/index.md`를 읽어 기존 결정·액션·주제·인물을 파악한다.

## 2. 쓰기 (모든 페이지는 [wiki-model.md](../wiki-model.md)를 따른다)
1. **회의 페이지** 생성
2. **결정**: 새 결정마다 페이지를 만든다. 기존 결정과 비교해,
   - 명시적으로 바꾸거나 취소했으면: 기존 결정을 `superseded` 또는 `reverted`로 바꾸고 양쪽에 `supersedes` / `superseded_by`를 적는다.
   - 애매하면: 둘 다 `active`로 두고 needs-review에 기록한다.
   - 비교는 **회의 날짜** 기준이다. 이번 회의가 기존 결정보다 이전 날짜면, 이번 결정이 기존 결정을 대체할 수 없다.
3. **액션**: 새 액션마다 페이지를 만든다. 기존 액션의 완료·취소·변경이 언급되면 상태를 갱신하고 진행 기록에 한 줄 추가한다.
4. **주제**: 관련 주제 페이지를 갱신하거나 새로 만든다.
5. **인물**: 참석자와 담당자 페이지를 갱신하거나 새로 만든다.
6. **glossary / open-questions / needs-review** 갱신. 이번 회의에서 해결된 미결 사항은 open-questions의 "해결됨" 섹션으로 옮기고 출처를 단다.
7. **overview** 갱신
8. **index** 갱신
9. **log**에 `## [오늘 날짜] ingest | <raw 경로> | schema <버전>` 추가

## 3. 공통 규칙
- 이번에 만들거나 고친 모든 페이지에서: `sources`에 이번 회의록 경로를 추가하고, `schema_version`을 현재 버전(`schema/VERSION`)으로 맞춘다.
- `raw/`, `schema/`, `governance/`, `SSOT.md`는 수정하지 않는다.

## 4. 마무리
1. `python3 tools/lint.py`를 실행해 ERROR가 0인지 확인한다. ERROR가 있으면 고친 뒤 다시 실행한다.
2. 사용자에게 보고한다: 만든 페이지, 고친 페이지, 새 needs-review 항목, lint 결과(WARN 포함).
3. 위키 커밋은 사용자에게 제안만 한다.
