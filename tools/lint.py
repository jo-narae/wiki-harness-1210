#!/usr/bin/env python3
"""회의록 하네스 기계적 lint.

판단 기준 원문은 schema/workflows/lint.md, schema/wiki-model.md 에 있다.
이 스크립트는 그중 기계적으로 확인할 수 있는 것만 검사하고, 아무 파일도 수정하지 않는다.

사용: python3 tools/lint.py            전체 점검 (ERROR가 있으면 종료코드 1)
      python3 tools/lint.py --pending  위키에 반영되지 않은 회의록 경로만 출력
"""
import datetime
import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

TYPE_DIRS = {"meeting": "meetings", "decision": "decisions", "action": "actions",
             "topic": "topics", "person": "people"}
SPECIAL = {"index", "log", "overview", "glossary", "open-questions", "needs-review"}
REQUIRED = {"meeting": ["date", "attendees"], "decision": ["id", "status", "decided_on"],
            "action": ["id", "status", "owner"]}
ENUM = {"decision": {"active", "superseded", "reverted"},
        "action": {"open", "done", "dropped", "unknown"}}
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
CITE_RE = re.compile(r"\[출처:\s*([^\]]+)\]")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

issues = []


def add(level, cat, msg):
    issues.append((level, cat, msg))


def git(*args):
    try:
        r = subprocess.run(["git", "-c", "core.quotepath=false", *args],
                           capture_output=True, text=True)
    except FileNotFoundError:
        return 127, ""
    return r.returncode, r.stdout


def unq(s):
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    return s


def parse_fm(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 3)
    if end == -1:
        return None, text
    block, body = text[4:end], text[end + 4:]
    fm, key = {}, None
    for line in block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s*-\s+(.*)$", line)
        if m and key is not None:
            if not isinstance(fm.get(key), list):
                fm[key] = []
            fm[key].append(unq(m.group(1)))
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            key, v = m.group(1), m.group(2).split(" #")[0].strip()
            if v.startswith("[") and v.endswith("]"):
                fm[key] = [unq(x) for x in v[1:-1].split(",") if x.strip()]
            elif v in ("", "null", "~"):
                fm[key] = None
            else:
                fm[key] = unq(v)
    return fm, body


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def raw_meetings():
    return sorted(glob.glob("raw/meetings/**/*.md", recursive=True))


def check_raw():
    if not os.path.isdir(".git"):
        add("ERROR", "RAW", "git 저장소가 아니다. RAW 불변 여부를 확인할 수 없다.")
        return
    code, _ = git("rev-parse", "--verify", "HEAD")
    if code == 0:
        _, out = git("log", "-M", "--format=@%h %ad", "--date=short",
                     "--name-status", "--diff-filter=MDR", "--", "raw/")
        commit = ""
        for line in out.splitlines():
            if line.startswith("@"):
                commit = line[1:]
            elif line.strip():
                parts = line.split("\t")
                what = {"M": "수정", "D": "삭제", "R": "이동·이름변경"}.get(parts[0][0], parts[0])
                add("ERROR", "RAW", f"커밋 {commit}에서 {' -> '.join(parts[1:])} {what}됨")
    _, out = git("status", "--porcelain", "-uall", "--", "raw/")
    for line in out.splitlines():
        st, path = line[:2], line[3:]
        if st == "??":
            add("WARN", "RAW", f"커밋되지 않은 회의록: {path} (넣은 즉시 커밋해야 한다)")
        elif st[0] == "A":
            add("WARN", "RAW", f"스테이징만 되고 커밋되지 않은 회의록: {path}")
        else:
            add("ERROR", "RAW", f"커밋된 RAW가 작업 트리에서 바뀜 ({st.strip()}): {path}")


def check_wiki(version):
    pages = {}
    for p in sorted(glob.glob("wiki/**/*.md", recursive=True)):
        key = os.path.relpath(p, "wiki")[:-3]
        with open(p, encoding="utf-8") as f:
            fm, body = parse_fm(f.read())
        pages[key] = (p, fm, body)

    inbound = {k: 0 for k in pages}
    covered = set()
    today = datetime.date.today().isoformat()

    for key, (p, fm, body) in pages.items():
        if fm is None:
            add("ERROR", "형식", f"{p}: frontmatter 없음")
            continue
        t = fm.get("type")
        for f in ("type", "title", "schema_version", "sources"):
            if f not in fm:
                add("ERROR", "형식", f"{p}: 공통 필드 '{f}' 없음")
        if t in TYPE_DIRS:
            if key.split("/")[0] != TYPE_DIRS[t] or "/" not in key:
                add("ERROR", "형식", f"{p}: type '{t}' 페이지는 wiki/{TYPE_DIRS[t]}/ 아래에 있어야 한다")
        elif t in SPECIAL:
            if key != t:
                add("ERROR", "형식", f"{p}: type '{t}' 페이지는 wiki/{t}.md 여야 한다")
        else:
            add("ERROR", "형식", f"{p}: 알 수 없는 type '{t}'")
        for f in REQUIRED.get(t, []):
            if not fm.get(f):
                add("ERROR", "형식", f"{p}: '{t}' 필수 필드 '{f}' 비어 있음")
        if t in ENUM and fm.get("status") and fm["status"] not in ENUM[t]:
            add("ERROR", "형식", f"{p}: status '{fm['status']}'는 허용되지 않는다 ({', '.join(sorted(ENUM[t]))})")
        if t in ("decision", "action") and fm.get("id") and fm["id"] != os.path.basename(key):
            add("ERROR", "형식", f"{p}: id '{fm['id']}'가 파일명과 다르다")

        sv = fm.get("schema_version")
        if version and sv and sv != version:
            add("WARN", "재생성", f"{p}: schema {sv}로 생성됨 (현재 {version}) → 재생성 대상")

        srcs = as_list(fm.get("sources"))
        if t in TYPE_DIRS and not srcs:
            add("ERROR", "출처", f"{p}: sources가 비어 있다")
        for s in srcs:
            if not (s.startswith("raw/") and os.path.isfile(s)):
                add("ERROR", "출처", f"{p}: sources의 '{s}'가 raw/ 아래에 없다")
        for m in CITE_RE.finditer(body):
            for s in m.group(1).split(","):
                s = s.split("#")[0].strip()
                if not (s.startswith("raw/") and os.path.isfile(s)):
                    add("ERROR", "출처", f"{p}: 본문 출처 '{s}'가 raw/ 아래에 없다")
                elif s not in srcs:
                    add("WARN", "출처", f"{p}: 본문 출처 '{s}'가 sources에 없다")

        for m in LINK_RE.finditer(body):
            tgt = m.group(1).strip()
            if tgt in pages:
                if tgt != key:
                    inbound[tgt] += 1
            else:
                add("ERROR", "링크", f"{p}: 깨진 링크 [[{tgt}]]")

        if t == "meeting":
            expected = "raw/meetings/" + key[len("meetings/"):] + ".md"
            if expected in srcs:
                covered.add(expected)
            else:
                add("ERROR", "출처", f"{p}: 대응하는 회의록 '{expected}'가 sources에 없다")
        if t == "decision":
            if fm.get("status") == "superseded" and not fm.get("superseded_by"):
                add("ERROR", "결정", f"{p}: superseded인데 superseded_by가 없다")
            for ref in as_list(fm.get("superseded_by")) + as_list(fm.get("supersedes")):
                if f"decisions/{ref}" not in pages:
                    add("ERROR", "결정", f"{p}: 없는 결정 '{ref}'를 가리킨다")
        if t == "action":
            due = fm.get("due")
            if fm.get("status") == "open" and due and DATE_RE.match(due) and due < today:
                add("WARN", "액션", f"{p}: 기한({due})이 지난 open 액션")

    idx = pages.get("index")
    idx_links = set(m.group(1).strip() for m in LINK_RE.finditer(idx[2])) if idx else set()
    if not idx:
        add("ERROR", "형식", "wiki/index.md 없음")
    for key, (p, fm, _) in pages.items():
        if fm and fm.get("type") in TYPE_DIRS:
            if inbound[key] == 0:
                add("WARN", "링크", f"{p}: 어디서도 링크되지 않은 고아 페이지")
            if idx and key not in idx_links:
                add("WARN", "링크", f"{p}: index.md에 없다")

    return [r for r in raw_meetings() if r not in covered]


def main():
    version = None
    if os.path.isfile("schema/VERSION"):
        with open("schema/VERSION") as f:
            version = f.read().strip()
    else:
        add("ERROR", "SCHEMA", "schema/VERSION 없음")
    check_raw()
    pending = check_wiki(version)

    if "--pending" in sys.argv:
        print("\n".join(pending))
        return 0

    for r in pending:
        add("INFO", "미반영", f"위키에 반영되지 않은 회의록: {r}")
    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    issues.sort(key=lambda i: (order[i[0]], i[1] != "RAW", i[1]))
    for level, cat, msg in issues:
        print(f"[{level}] {cat}: {msg}")
    n = {lv: sum(1 for i in issues if i[0] == lv) for lv in order}
    print(f"\n요약: ERROR {n['ERROR']} · WARN {n['WARN']} · INFO {n['INFO']} (schema {version})")
    return 1 if n["ERROR"] else 0


if __name__ == "__main__":
    sys.exit(main())
