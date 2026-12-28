"""F13, Chapter 12, fig:impd-opening. The rounds of the rumor, up to person 30.
"""

from mhb.figlib import FULL, figure

TOP = 30
ROUNDS, KNOWN = [[1]], {1}
while ROUNDS[-1]:
    new = [m for n in ROUNDS[-1] for m in (2 * n, 3 * n + 1) if m not in KNOWN and m <= TOP]
    KNOWN |= set(new)
    ROUNDS.append(new)
ROUNDS.pop()
assert ROUNDS == [[1], [2, 4], [7, 8, 13], [14, 22, 16, 25, 26], [28]] and len(KNOWN) == 12
CALLS = [(n, m, k) for n in sorted(KNOWN) for k, m in enumerate((2 * n, 3 * n + 1)) if m <= TOP]
ROUND = {n: r for r, row in enumerate(ROUNDS) for n in row}
assert len(CALLS) == 12 and [(n, m) for n, m, _ in CALLS if ROUND[m] == ROUND[n]] == [(2, 4)]
PLACE = {14: 0, 22: 1, 16: 2, 25: 3, 26: 4, 28: 0, 7: 0.5, 8: 2.5, 13: 4, 2: 0.5, 4: 3.25, 1: 1.875}

HI = 2.3
ALT = ("Five rows of circles with numbers, one row for each round, with the round 0 at the top. Row 0 has 1. Row 1 has 2 and 4. Row 2 has 7, 8 and 13. Row 3 has 14, 22, 16, 25 and 26. Row 4 has 28. "
       "Solid arrows lead from a person to the double number: from 1 to 2, from 2 to 4 in the same row, from 4 to 8, from 7 to 14, from 8 to 16, from 13 to 26 and from 14 to 28. "
       "Dashed arrows lead to three times the number plus 1: from 1 to 4, from 2 to 7, from 4 to 13, from 7 to 22 and from 8 to 25.")


@figure("f13-impd-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    r, dy = 0.29, (h - 0.7) / 4
    at = {n: (2.3 + 1.95 * PLACE[n], h - 0.35 - dy * ROUND[n]) for n in KNOWN}
    for k in range(5):
        y = h - 0.35 - dy * k
        c.label((1.15, y), str(k), pos="center", size="small", color="muted")
    c.text((0.05, h - 0.35), "round", pos="right", size="footnotesize", color="muted", gap=0)
    for n, m, k in CALLS:
        (x, y), (u, v) = at[n], at[m]
        d = ((u - x) ** 2 + (v - y) ** 2) ** 0.5
        a, b = (u - x) / d, (v - y) / d
        c.arrow((x + r * a, y + r * b), (u - (r + 0.04) * a, v - (r + 0.04) * b), color="accent" if k == 0 else "muted", width=1.0, dash="dashed" if k else "solid")
    for n, p in at.items():
        c.circle(p, r, color="ink", width=0.8, fill="white", layer=4)
        c.label(p, str(n), pos="center", size="small")
    x = w - 2.0
    for k, (y, t) in enumerate(((h - 0.45, "2n"), (h - 1.0, "3n + 1"))):
        c.arrow((x, y), (x + 0.8, y), color="muted" if k else "accent", width=1.0, dash="dashed" if k else "solid")
        c.label((x + 0.9, y), t, pos="right", size="footnotesize", gap=0)
