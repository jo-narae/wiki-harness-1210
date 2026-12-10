# 회의록 하네스

작업을 시작하기 전에 **[SSOT.md](SSOT.md)를 먼저 읽는다.** 무엇이 진실이고 누가 무엇을 바꿀 수 있는지는 그 문서와 `governance/`가 정한다.
이 파일은 진입점일 뿐이며 규칙을 담지 않는다.

## 폴더 안내
| 경로 | 무엇 |
|---|---|
| `SSOT.md` | 메타 SSOT |
| `governance/` | SSOT별 관리 문서 (RAW, SCHEMA, GIT, DERIVED) |
| `raw/meetings/` | 회의록 원본 (SSOT) |
| `schema/` | 해석·위키 구조·작업 절차 규칙 (SSOT) |
| `policy/git.md` | git 관리 정책 (SSOT) |
| `wiki/` | 파생 위키 |
| `.claude/skills/` | 작업 명령 (schema/workflows/를 실행하는 껍데기) |
| `tools/` | 기계적 점검 스크립트 |

## 작업 명령
| 명령 | 절차 문서 |
|---|---|
| `/ingest <raw 경로>` | [schema/workflows/ingest.md](schema/workflows/ingest.md) |
| `/ask <질문>` | [schema/workflows/query.md](schema/workflows/query.md) |
| `/lint` | [schema/workflows/lint.md](schema/workflows/lint.md) |
| `/rebuild` | [schema/workflows/rebuild.md](schema/workflows/rebuild.md) |
