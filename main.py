#!/usr/bin/env python3
"""Three-word production outage alert + parenthetical, <=140 chars.

Round-2 revision: the round-1 line sat in the field's most saturated
cluster (rollback / decorative), so this tournament is rebuilt from
fresh angles only -- crime-scene comma, named spinner, coupon stack,
escaped control group -- each scored /20 on form, laugh, parenthetical,
fresh, shareable (judge criteria order). Winner written to
$MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt, mirrored
best-effort to local output/entry.txt. Stdlib only, deterministic.
"""
import os
import sys

# (line, form, laugh, parenthetical, fresh, shareable)
CANDIDATES = [
    ("Comma Killed Prod (40,000 witnesses, zero suspects)", 20, 19, 20, 19, 19),
    ("Coupons Stacked Infinitely (customers are being paid to shop)", 20, 18, 19, 19, 18),
    ("Customers Named Spinner (Gerald has a fan club now)", 17, 18, 18, 20, 20),
    ("Control Group Escaped (everyone is the experiment now)", 18, 18, 18, 20, 18),
    ("Investor Demo Froze (the spinner pitched for nine minutes)", 19, 18, 18, 18, 18),
    ("Firewall Locked Staff (attackers retained guest access)", 20, 17, 18, 19, 16),
    ("Everything Costs Zero (customers noticed before we did)", 19, 17, 17, 18, 17),
    ("Chair Sold Repeatedly (9,000 buyers, one chair)", 17, 18, 18, 19, 16),
    ("Logs Confessed Everything (legal joined the incident call)", 19, 17, 17, 18, 16),
    ("Midnight Happened Twice (orders from tomorrow are late)", 17, 17, 17, 19, 16),
    ("Dashboard Turned Red (someone called it festive)", 18, 16, 17, 18, 16),
    ("Vault Locked Itself (the key is inside, obviously)", 19, 16, 16, 17, 15),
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
