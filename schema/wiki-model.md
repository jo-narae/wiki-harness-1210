# wiki-model.md — 위키 구조 규칙

## 1. 디렉터리
```
wiki/
  index.md            전체 페이지 목록 (내용 기준)
  log.md              작업 기록 (시간순, 추가만)
  overview.md         전체 현황 요약
  glossary.md         용어집
  open-questions.md   회의에서 결론 나지 않은 사항
  needs-review.md     사람이 검토할 모순·애매한 해석
  meetings/           회의 1건 = 1페이지
  decisions/          결정 1건 = 1페이지
  actions/            액션아이템 1건 = 1페이지
  topics/             프로젝트·주제별 현재 상태
  people/             사람별 페이지
```

## 2. 한 사실은 한 곳에
- 결정의 내용은 `decisions/`에만, 액션의 내용은 `actions/`에만 적는다.
- 회의·주제·사람 페이지에서는 결정과 액션을 링크로만 가리키고 내용을 옮겨 적지 않는다. 한 줄 제목 정도는 링크 옆에 둘 수 있다.

## 2.1 과거 페이지는 고치지 않는다
히스토리를 보존하기 위해, 한 번 만든 **회의·결정·액션 페이지는 이후 회의를 반영할 때 고치지 않는다.** status를 포함한 frontmatter와 본문을 모두 그대로 둔다.
- 결정과 액션의 `status`는 **페이지를 만든 회의 시점의 값**이다. 이후에 바뀌어도 갱신하지 않는다.
- 이후 회의에서 생긴 변화는 다음 곳에만 기록한다.
  - 그 회의의 회의 페이지
  - 결정을 바꾸거나 취소했으면, 새 결정 페이지의 `supersedes`
  - 관련 주제 페이지 (현재 상태, 유효한 결정, 진행 중 액션, 경과)
- 어떤 결정을 나중 결정의 `supersedes`가 가리키면, 그 결정은 더 이상 유효하지 않다. 지금 유효한지는 이렇게 판단하고, 과거 결정 페이지의 `status`로 판단하지 않는다.
- 주제·인물·index·overview·glossary·open-questions·needs-review는 현재 상태를 보여주는 페이지라서 ingest 때마다 갱신한다.

## 3. 파일명과 ID
| 유형 | 파일 | ID |
|---|---|---|
| meeting | `meetings/<raw/meetings/ 아래 경로와 같은 경로>.md` | 파일 경로 |
| decision | `decisions/D-<회의날짜>-<순번>.md` | 예: `D-2026-12-03-01` |
| action | `actions/A-<회의날짜>-<순번>.md` | 예: `A-2026-12-03-01` |
| topic | `topics/<주제-슬러그>.md` | 슬러그 |
| person | `people/<이름>.md` | 이름 |

- 순번은 같은 날짜의 회의들을 raw 경로 순으로 놓고, 회의록 안에서 등장한 순서대로 매긴다. 이렇게 하면 다시 생성해도 같은 ID가 나온다.
- 날짜가 미상이면 `D-unknown-<순번>`을 쓴다.
- 새 주제·인물을 만들기 전에 기존 페이지가 있는지 index.md에서 먼저 확인한다.

## 4. frontmatter
lint 스크립트가 읽을 수 있도록 **평평한 형식**만 쓴다. 값은 문자열, 목록은 `- 항목` 줄 또는 `[a, b]`.

### 공통 필드 (모든 페이지)
```yaml
type: decision        # meeting | decision | action | topic | person | index | log | overview | glossary | open-questions | needs-review
title: 결제 모듈 외주 진행
schema_version: 0.1.0 # 이 페이지를 생성·갱신한 schema 버전
sources:              # 근거가 된 RAW 경로 (index, log는 비워도 됨)
  - raw/meetings/2026-03-14_경영회의.md
```

### 유형별 추가 필드
| 유형 | 필드 |
|---|---|
| meeting | `date`, `attendees` (목록) |
| decision | `id`, `status` (active / superseded / reverted. 만든 시점의 값이며 보통 active, 2.1장), `decided_on`, `supersedes`, `topics` |
| action | `id`, `status` (open / done / dropped / unknown. 만든 시점의 값, 2.1장), `owner`, `due` (YYYY-MM-DD), `from_decision` |
| topic | `status` (선택) |
| person | 없음 |

- `superseded_by`는 쓰지 않는다. 쓰려면 과거 결정 페이지를 고쳐야 하기 때문이다 (2.1장).

## 5. 출처 표기
- 본문의 사실 문장 끝에 `[출처: raw/meetings/파일.md]`를 단다. 여러 개면 쉼표로 구분한다.
- 본문에 쓴 출처는 모두 frontmatter `sources`에도 있어야 한다.
- 출처를 달 수 없는 내용은 쓰지 않는다.

## 6. 링크 표기
- 위키 페이지끼리는 `wiki/` 기준 경로로 Obsidian 링크를 쓴다. 예: `[[decisions/D-2026-12-03-01]]`, `[[people/김OO|김OO]]`
- decision·action·topic·person·meeting 페이지는 다른 페이지에서 최소 한 번 링크되어야 하고, index.md에 올라가 있어야 한다.

## 7. 페이지 템플릿

### meeting
```markdown
# <회의명> (<날짜>)
## 참석자
## 안건별 요약
## 결정
- [[decisions/D-...]] 한 줄 제목
## 액션아이템
- [[actions/A-...]] 한 줄 제목          (이번 회의에서 새로 생긴 액션)
- 기존 액션 상태 변화: [[actions/A-...]] 완료 / 취소 / 변경 [출처: ...]
## 미결 사항
## 기타
- 홀드된 기존 액션: [[actions/A-...]] 홀드 사유 [출처: ...]
- 그 밖에 위 섹션에 들어가지 않는 내용
```

### decision
```markdown
# <결정 제목>
## 내용
## 배경
## 대체한 결정    (supersedes가 있을 때)
## 관련           (회의, 주제, 액션 링크)
```

### action
```markdown
# <할 일>
## 내용
## 기록          (만든 회의와 출처. 이후 회의의 상태 변화는 적지 않는다, 2.1장)
```

### topic
```markdown
# <주제>
## 현재 상태      (유효한 결정 기준 요약)
## 유효한 결정
## 진행 중 액션
## 경과          (회의별 흐름)
```

### person
```markdown
# <이름>
## 역할·담당 영역
## 맡은 액션
## 참석한 회의
```

### needs-review 항목
```markdown
## <요약>
- 무엇이 충돌하는가 / 무엇이 애매한가
- 관련: [[...]] [출처: ...]
- 해소 방법 제안: (raw 정정 기록 추가, 다음 회의에서 확인 등)
```
needs-review의 항목은 위키를 손으로 고쳐서 해소하지 않는다. RAW나 SCHEMA가 바뀐 뒤 다시 생성되면서 사라진다.

## 8. index.md와 log.md
- **index.md**: 유형별 섹션에 `- [[경로]] — 한 줄 요약` 형식으로 모든 페이지를 나열한다. ingest 때마다 갱신한다.
- **log.md**: `## [YYYY-MM-DD] <작업> | <대상> | schema <버전>` 형식으로 아래에 추가만 한다. 작업은 ingest 또는 rebuild다.
