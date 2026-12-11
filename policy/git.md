# policy/git.md — git 관리 정책

> SSOT. 이 저장소의 **변경을 어떻게 기록하고 이력을 어떻게 보존하는지**를 정한다.
> 관리 규칙: [governance/GIT.md](../governance/GIT.md)
> 표기: "(제안)"이 붙은 항목은 아직 확정되지 않았다.

## 1. 범위
- 저장소 전체를 git으로 관리한다: `SSOT.md`, `governance/`, `policy/`, `raw/`, `schema/`, `wiki/`, 실행 도구.
- Obsidian 설정(`.obsidian/`)은 `.gitignore`로 전부 제외한다.

## 2. 이력 보존
lint는 git 이력으로 RAW 변조를 탐지한다([governance/RAW.md](../governance/RAW.md) 5장). 이력이 바뀌면 탐지가 무력해지므로 다음을 하지 않는다.
- 이미 만든 커밋을 고치는 작업: `commit --amend`, `rebase`, `reset`으로 커밋 지우기, `filter-branch` 등
- 강제 푸시 (`push --force`)
- `raw/`의 파일을 지우거나 이동하는 커밋, `raw/`를 건드리는 커밋의 `revert`

`wiki/` 등 RAW가 아닌 변경은 `revert`로 되돌릴 수 있다. 되돌리는 것도 새 커밋으로 남긴다.

## 3. 브랜치
- `main` 하나만 쓴다.
- 원격 저장소: GitHub `jo-narae/wiki-harness-1210` (public, `origin`). https://github.com/jo-narae/wiki-harness-1210

## 4. 커밋 단위
**한 커밋에는 한 종류의 변경만 담는다.** 종류가 섞이면 이력에서 무엇이 왜 바뀌었는지 추적할 수 없다.

| 종류 | 담는 파일 | 단위 |
|---|---|---|
| raw | `raw/`에 새로 추가하는 파일만 | (제안) 회의록 1건 = 커밋 1개 |
| schema | `schema/` (VERSION, CHANGELOG 포함) | 버전 1개 = 커밋 1개 |
| wiki | `wiki/` | ingest 1건 또는 rebuild 1회 = 커밋 1개 |
| governance | `SSOT.md`, `governance/`, `policy/` | 변경 1건 = 커밋 1개 |
| tools | `CLAUDE.md`, `.claude/`, `tools/`, `.gitignore` | 변경 1건 = 커밋 1개 |

- raw 커밋에는 다른 파일을 섞지 않는다. 특히 같은 회의록의 ingest 결과(wiki)와 한 커밋에 넣지 않는다.

## 5. 커밋 메시지 (제안)
```
<종류>: <요약>

<필요하면 본문>
```
| 종류 | 예 |
|---|---|
| raw | `raw: 2026-12-03_결제개편주간회의 확정` |
| schema | `schema: 0.2.0 회의록 양식 기반 해석으로 변경` |
| wiki | `wiki: ingest raw/meetings/2026-12-03_결제개편주간회의.md` / `wiki: rebuild (schema 0.2.0, 회의록 12건)` |
| governance | `governance: git 정책 추가` |
| tools | `tools: lint에 양식 점검 추가` |

## 6. 누가 커밋하는가
- 커밋도 수정이다. 수정 권한은 [SSOT.md](../SSOT.md) 4장을 따른다.
- AI는 사용자가 지시한 경우에만 커밋한다. 지시가 없으면 커밋할 내용과 메시지를 제안한다.
