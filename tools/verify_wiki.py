#!/usr/bin/env python3
"""위키 기계 검증 (적재 후 검증 1단계).

판단 기준 원문은 schema/wiki-model.md(3장 파일명·ID, 4장 frontmatter, 7장 템플릿)와
schema/workflows/review.md 1장에 있다. 이 스크립트는 그 규칙을 기계적으로 확인만 하고,
아무 파일도 수정하지 않는다. 출처·링크·RAW 불변 점검은 tools/lint.py가 맡는다.

사용: python3 tools/verify_wiki.py     (ERROR가 있으면 종료코드 1)
"""
import glob
import os
import re
import sys

sys.dont_write_bytecode = True  # tools/에 __pycache__를 남기지 않는다
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lint import parse_fm, as_list  # noqa: E402  (lint.py가 저장소 루트로 chdir 한다)

DATE = r"\d{4}-\d{2}-\d{2}"
DATE_RE = re.compile(rf"^{DATE}$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
ID_RE = {"decision": re.compile(rf"^D-({DATE}|unknown)-(\d{{2,}})$"),
         "action": re.compile(rf"^A-({DATE}|unknown)-(\d{{2,}})$")}
TYPE_DIRS = {"meeting": "meetings", "decision": "decisions", "action": "actions",
             "topic": "topics", "person": "people"}
SPECIAL = {"index", "log", "overview", "glossary", "open-questions", "needs-review"}
COMMON = ["type", "title", "schema_version", "sources"]
FIELDS = {  # wiki-model.md 4장
    "meeting": ["date", "attendees"],
    "decision": ["id", "status", "decided_on", "supersedes", "topics"],
    "action": ["id", "status", "owner", "due", "from_decision"],
    "topic": ["status"],
    "person": [],
}
OPTIONAL = {"topic": {"status"}}  # wiki-model.md 4장에서 (선택)인 필드
REQUIRED = {"meeting": ["date", "attendees"], "decision": ["id", "status", "decided_on"],
            "action": ["id", "status", "owner"]}
ENUM = {"decision": {"active", "superseded", "reverted"},
        "action": {"open", "done", "dropped", "unknown"}}
SECTIONS = {  # wiki-model.md 7장. (이름, 필수 여부)
    "meeting": [("참석자", 1), ("안건별 요약", 1), ("결정", 1), ("액션아이템", 1), ("미결 사항", 1), ("기타", 0)],
    "decision": [("내용", 1), ("배경", 1), ("대체한 결정", 0), ("관련", 1)],
    "action": [("내용", 1), ("기록", 1)],
    "topic": [("현재 상태", 1), ("유효한 결정", 1), ("진행 중 액션", 1), ("경과", 1)],
    "person": [("역할·담당 영역", 1), ("맡은 액션", 1), ("참석한 회의", 1)],
}
LOG_RE = re.compile(rf"^## \[{DATE}\] (ingest|rebuild) \| .+ \| schema \d+\.\d+\.\d+$")
BAD_NAME = set('/#[]|')

issues = []


def add(level, cat, msg):
    issues.append((level, cat, msg))


def main():
    version = open("schema/VERSION").read().strip() if os.path.isfile("schema/VERSION") else None
    pages = {}
    for p in sorted(glob.glob("wiki/**/*.md", recursive=True)):
        key = os.path.relpath(p, "wiki")[:-3]
        with open(p, encoding="utf-8") as f:
            fm, body = parse_fm(f.read())
        pages[key] = (p, fm or {}, body, fm is not None)

    ids = {"decision": {}, "action": {}}
    for key, (p, fm, body, has_fm) in pages.items():
        if not has_fm:
            add("ERROR", "frontmatter", f"{p}: frontmatter 없음")
            continue
        t = fm.get("type")
        name = os.path.basename(key)

        # 위치·파일명
        if t in TYPE_DIRS:
            if key.split("/")[0] != TYPE_DIRS[t]:
                add("ERROR", "파일명", f"{p}: type '{t}'는 wiki/{TYPE_DIRS[t]}/ 아래에 있어야 한다")
        elif t in SPECIAL:
            if key != t:
                add("ERROR", "파일명", f"{p}: type '{t}'는 wiki/{t}.md 여야 한다")
        else:
            add("ERROR", "frontmatter", f"{p}: 알 수 없는 type '{t}'")
            continue
        if BAD_NAME & set(name):
            add("ERROR", "파일명", f"{p}: 파일명에 쓸 수 없는 문자가 있다 ({''.join(sorted(BAD_NAME))})")

        # frontmatter 필드
        for f in COMMON:
            if f not in fm:
                add("ERROR", "frontmatter", f"{p}: 공통 필드 '{f}' 없음")
        sv = fm.get("schema_version")
        if sv and not SEMVER_RE.match(sv):
            add("ERROR", "frontmatter", f"{p}: schema_version '{sv}' 형식 오류 (X.Y.Z)")
        if t in FIELDS:
            for f in FIELDS[t]:
                if f not in fm and f not in OPTIONAL.get(t, set()):
                    add("WARN", "frontmatter", f"{p}: '{t}' 필드 '{f}' 없음 (값이 없으면 빈 칸으로 둔다)")
            for f in REQUIRED.get(t, []):
                if f in fm and not fm.get(f):
                    add("ERROR", "frontmatter", f"{p}: 필수 필드 '{f}' 비어 있음")
            for f in fm:
                if f not in COMMON and f not in FIELDS[t]:
                    if f == "superseded_by" and sv != version:
                        continue  # 이전 schema에서는 허용된 필드. 재생성 대상으로 따로 잡힌다
                    level = "ERROR" if f == "superseded_by" else "WARN"
                    why = " (0.3.0부터 쓰지 않는다, wiki-model.md 2.1장)" if f == "superseded_by" else ""
                    add(level, "frontmatter", f"{p}: 스키마에 없는 필드 '{f}'{why}")
        if t in ENUM and fm.get("status") and fm["status"] not in ENUM[t]:
            add("ERROR", "frontmatter", f"{p}: status '{fm['status']}' 허용 안 됨 ({', '.join(sorted(ENUM[t]))})")

        # 유형별 규칙
        if t == "meeting":
            raw = "raw/meetings/" + key[len("meetings/"):] + ".md"
            if not os.path.isfile(raw):
                add("ERROR", "파일명", f"{p}: 같은 경로의 회의록 '{raw}'가 없다")
            d = fm.get("date")
            if d and d != "미상" and not DATE_RE.match(d):
                add("ERROR", "frontmatter", f"{p}: date '{d}' 형식 오류")
            m = re.match(rf"^({DATE})", os.path.basename(raw))
            if d and m and DATE_RE.match(d) and d != m.group(1):
                add("ERROR", "frontmatter", f"{p}: date '{d}'가 회의록 파일명 날짜 '{m.group(1)}'와 다르다")
            if not as_list(fm.get("attendees")):
                add("ERROR", "frontmatter", f"{p}: attendees가 비어 있다")
        if t in ("decision", "action"):
            m = ID_RE[t].match(name)
            if not m:
                add("ERROR", "파일명", f"{p}: 파일명이 {'D' if t == 'decision' else 'A'}-<회의날짜>-<순번> 형식이 아니다")
            else:
                ids[t].setdefault(m.group(1), []).append(int(m.group(2)))
            if fm.get("id") and fm["id"] != name:
                add("ERROR", "파일명", f"{p}: id '{fm['id']}'가 파일명과 다르다")
            if m and m.group(1) != "unknown" and not any(
                    pk.startswith("meetings/" + m.group(1)) for pk in pages):
                add("ERROR", "파일명", f"{p}: ID 날짜 {m.group(1)}의 회의 페이지가 없다")
        if t == "decision":
            don = fm.get("decided_on")
            if don and not DATE_RE.match(don):
                add("ERROR", "frontmatter", f"{p}: decided_on '{don}' 형식 오류")
            m = ID_RE[t].match(name)
            if don and m and m.group(1) != "unknown" and don != m.group(1):
                add("ERROR", "frontmatter", f"{p}: decided_on '{don}'이 ID 날짜와 다르다")
            for ref in as_list(fm.get("supersedes")):
                rk = "decisions/" + ref
                if rk not in pages:
                    add("ERROR", "결정", f"{p}: supersedes '{ref}' 페이지가 없다")
                    continue
                rd = pages[rk][1].get("decided_on")
                if don and rd and rd > don:
                    add("ERROR", "결정", f"{p}: 더 나중 결정 '{ref}'({rd})를 대체할 수 없다 (회의 날짜 기준)")
            for tp in as_list(fm.get("topics")):
                if "topics/" + tp not in pages:
                    add("ERROR", "결정", f"{p}: topics의 '{tp}' 주제 페이지가 없다")
            if as_list(fm.get("supersedes")) and "## 대체한 결정" not in body:
                add("WARN", "구조", f"{p}: supersedes가 있는데 '## 대체한 결정' 섹션이 없다")
        if t == "action":
            due = fm.get("due")
            if due and not DATE_RE.match(due):
                add("ERROR", "frontmatter", f"{p}: due '{due}' 형식 오류 (YYYY-MM-DD)")
            for ref in as_list(fm.get("from_decision")):
                if "decisions/" + ref not in pages:
                    add("ERROR", "액션", f"{p}: from_decision '{ref}' 페이지가 없다")
        if t in ("topic", "person") and fm.get("title") and t == "person" and fm["title"] != name:
            add("WARN", "파일명", f"{p}: 인물 페이지 title '{fm['title']}'이 파일명과 다르다")

        # 템플릿 구조. 현재 schema 페이지는 ERROR, 이전 schema 페이지는 WARN (재생성 대상)
        if t in SECTIONS:
            h1 = re.findall(r"^# .+$", body, re.M)
            if len(h1) != 1:
                add("ERROR", "구조", f"{p}: H1 제목이 {len(h1)}개 (1개여야 한다)")
            current = not version or sv == version
            lv = "ERROR" if current else "WARN"
            tail = "" if current else f" (schema {sv} 페이지, 재생성 대상)"
            found = re.findall(r"^## (.+?)\s*$", body, re.M)
            expected = [s for s, _ in SECTIONS[t]]
            for s, req in SECTIONS[t]:
                if req and s not in found:
                    add(lv, "구조", f"{p}: 필수 섹션 '## {s}' 없음{tail}")
            order = [s for s in found if s in expected]
            if order != sorted(order, key=expected.index):
                add("WARN", "구조", f"{p}: 섹션 순서가 템플릿과 다르다 ({' → '.join(order)}){tail}")
            for s in found:
                if s not in expected:
                    add("WARN", "구조", f"{p}: 템플릿에 없는 섹션 '## {s}'{tail}")

    # 순번 연속성
    for t, by_date in ids.items():
        for d, nums in by_date.items():
            if sorted(nums) != list(range(1, len(nums) + 1)):
                add("WARN", "파일명", f"{t} {d}: 순번이 01부터 연속이 아니다 ({sorted(nums)})")

    # log 형식
    if "log" in pages:
        for line in pages["log"][2].splitlines():
            if line.startswith("## ") and not LOG_RE.match(line):
                add("ERROR", "구조", f"wiki/log.md: 형식이 다른 기록 '{line}'")

    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    issues.sort(key=lambda i: (order[i[0]], i[1]))
    for level, cat, msg in issues:
        print(f"[{level}] {cat}: {msg}")
    n = {lv: sum(1 for i in issues if i[0] == lv) for lv in order}
    print(f"\n요약: ERROR {n['ERROR']} · WARN {n['WARN']} · INFO {n['INFO']} "
          f"(페이지 {len(pages)}개, schema {version})")
    return 1 if n["ERROR"] else 0


if __name__ == "__main__":
    sys.exit(main())
