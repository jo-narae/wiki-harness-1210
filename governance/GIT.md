# governance/GIT.md — GIT 정책 관리 문서

> [SSOT.md](../SSOT.md)가 지정한 GIT 정책([policy/git.md](../policy/git.md))의 관리 규칙.
> 표기: "(제안)"이 붙은 항목은 아직 확정되지 않았다.

## 1. 범위
- GIT 정책은 `policy/git.md` 한 파일이다.
- 변경을 기록하는 방법(커밋 단위, 메시지, 이력 보존, 브랜치)만 담는다.
- 무엇을 바꿔도 되는지는 담지 않는다. 그것은 각 SSOT의 관리 문서와 SSOT.md 4장이 정한다.

## 2. 변경 절차
- 변경하면 policy/git.md에 맞춰 governance 커밋으로 남긴다.
- (제안) 이력 보존 규칙(policy/git.md 2장)을 완화하는 변경은, RAW 변조 탐지([RAW.md](RAW.md) 5장)에 미치는 영향을 함께 적는다.

## 3. 미결 사항
| 항목 | 현재 상태 |
|---|---|
| 원격 저장소 | 확정: GitHub `jo-narae/wiki-harness-1210`, public (2026-12-11) |
| raw 커밋 단위 | 제안: 회의록 1건 = 커밋 1개 |
| 커밋 메시지 형식 | 제안 |
