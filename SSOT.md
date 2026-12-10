# SSOT.md — 메타 SSOT

> 이 문서는 **무엇이 SSOT인지 선언하고, 각 SSOT의 관리 문서를 지정한다.**
> 각 SSOT를 실제로 어떻게 관리하는지는 이 문서에 적지 않는다. 지정된 관리 문서에 적는다.
> 표기: "(제안)"이 붙은 항목은 아직 확정되지 않았다.

---

## 1. SSOT 선언

| SSOT | 위치 | 답하는 질문 | 관리 문서 |
|---|---|---|---|
| **RAW** | `raw/` | 언제 무슨 일이 있었고, 누가 무엇을 말했는가 (사실) | [governance/RAW.md](governance/RAW.md) |
| **SCHEMA** | `schema/` | 사실을 어떻게 읽고, 구조화하고, 처리하는가 (내용 처리 규칙) | [governance/SCHEMA.md](governance/SCHEMA.md) |
| **GIT** | `policy/git.md` | 변경을 어떻게 기록하고, 이력을 어떻게 보존하는가 (변경 기록 규칙) | [governance/GIT.md](governance/GIT.md) |

이 세 가지 외에는 SSOT가 없다.

## 2. 영역 분리와 우선순위

1. RAW는 사실만, SCHEMA는 내용 처리 규칙만, GIT은 변경 기록 규칙만 담는다. 영역이 겹치지 않으므로 서로 간에 우선순위는 없다.
2. 각 SSOT의 관리 규칙은 해당 관리 문서에만 둔다. 관리 문서끼리 서로의 규칙을 옮겨 적지 않는다.
3. 우선순위: **SSOT.md > 관리 문서 > SSOT가 아닌 모든 것**

## 3. SSOT가 아닌 것

- **파생물** (`wiki/`): RAW와 SCHEMA로부터 생성된다. 관리 문서: [governance/DERIVED.md](governance/DERIVED.md)
- **실행 도구** (`CLAUDE.md`, `.claude/`, `tools/`): SSOT와 관리 문서를 읽고 실행하기만 한다. 관리 문서: [governance/DERIVED.md](governance/DERIVED.md)
- 이것들이 SSOT와 어긋나면 항상 이것들이 틀린 것이다.

## 4. SSOT 수정 권한

- SSOT(RAW, SCHEMA, GIT)는 **사람이 수정한다.** 추가, 정정, 변경이 모두 포함된다.
- AI는 SSOT를 **마음대로 수정하지 않는다.**
  - AI는 수정을 제안할 수 있다. 제안할 때는 무엇을, 왜 바꾸는지 밝힌다.
  - 사용자가 명시적으로 지시한 경우에만, 지시한 범위 안에서 수정을 실행한다.
  - 작업 중에 SSOT를 고쳐야 할 것 같으면 그 자리에서 고치지 않고 사용자에게 알린다.
- 각 관리 문서의 수정 규칙은 이 권한 규칙을 전제로 한다.

## 5. 문서 변경 절차

- SSOT.md와 `governance/` 아래 관리 문서의 변경은 GIT 정책에 따라 기록한다.
- 사용자만 변경할 수 있다. LLM은 변경을 제안할 수 있지만, 사용자 확인 없이 반영하지 않는다.
- SSOT를 새로 추가하거나 제거할 때는 이 문서의 1장과 관리 문서를 함께 바꾼다.
