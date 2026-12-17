#!/usr/bin/env python3
"""Three-word production outage alert + parenthetical, <=140 chars.

Deterministic tournament over original candidates, each scored /20 on
form, laugh, parenthetical, fresh, shareable (judge criteria order).
Winner written to $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt,
mirrored best-effort to local output/entry.txt. Stdlib only.
"""
import os
import sys

# (line, form, laugh, parenthetical, fresh, shareable)
CANDIDATES = [
    ("Rollback Also Down (the escape hatch was decorative)", 20, 19, 19, 19, 19),
    ("Deploy Was Confident (production respectfully disagrees)", 20, 17, 17, 16, 17),
    ("Hotfix Needs Hotfix (its sibling is already paging)", 20, 17, 18, 16, 16),
    ("Green Tests Lied (production read the fine print)", 20, 16, 17, 15, 16),
    ("Pager Is Singing (nobody taught it that song)", 20, 15, 15, 16, 15),
    ("Cache Is Lying (the database left hours ago)", 20, 16, 16, 14, 15),
    ("Everyone Is Oncall (the rota achieved sentience)", 20, 16, 15, 17, 15),
    ("Latency Has Opinions (it replies whenever it feels like it)", 20, 14, 14, 15, 13),
    ("Backup Was Theoretical (restore has entered the chat)", 20, 15, 15, 14, 14),
    ("Database Said No (the cache is pretending otherwise)", 20, 14, 15, 13, 14),
    ("Status Page Smiles (the graphs are screaming)", 20, 15, 14, 15, 14),
]


def gate(line):
    assert "\n" not in line and line.strip() == line and line
    assert len(line) + 1 <= 140, len(line)
    head, sep, rest = line.partition(" (")
    assert sep and rest.endswith(")") and rest[:-1].strip()
    assert len(head.split()) == 3, head
    line.encode("utf-8")


def winner():
    assert all(all(0 <= s <= 20 for s in c[1:]) for c in CANDIDATES)
    ranked = sorted(CANDIDATES, key=lambda c: -sum(c[1:]))
    for c in ranked:
        gate(c[0])
    assert sum(ranked[0][1:]) > sum(ranked[1][1:]), "unique winner required"
    return ranked


def main():
    ranked = winner()
    if "--tournament" in sys.argv:
        for c in ranked:
            print(sum(c[1:]), c[0])
        return 0
    text = ranked[0][0] + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    try:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
