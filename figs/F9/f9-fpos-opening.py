"""F9, Chapter 4, fig:fpos-opening. Finite pieces of a set b that meet five demands one after the other."""

from mhb.figlib import FULL, figure, tint

N = 8
SETS = [("\\emptyset", lambda k: False), ("\\omega", lambda k: True), ("\\{0, 2, 4, \\dots\\}", lambda k: k % 2 == 0),
        ("\\{2, 3, 5, \\dots\\}", lambda k: k > 1 and all(k % d for d in range(2, k))),
        ("\\{0, 1, 4, \\dots\\}", lambda k: any(m * m == k for m in range(k + 1)))]


def run():
    """The rows: the piece after each demand, the new place or None, and the place of the difference."""
    p, rows = {}, []
    for _, a in SETS:
        new = None
        if all(p[k] == a(k) for k in p):
            new = min(k for k in range(N) if k not in p)
            p = {**p, new: not a(new)}
        rows.append((p, new, min(k for k in p if p[k] != a(k))))
    return rows


ROWS = run()
assert [r[1] for r in ROWS] == [0, 1, 2, None, None] and [r[2] for r in ROWS] == [0, 1, 2, 0, 1]
assert {k: int(v) for k, v in ROWS[-1][0].items()} == {0: 1, 1: 0, 2: 0}

ALT = ("Five rows of eight boxes for the places 0 to 7. On the left each row has a demand: b is different from the empty "
       "set, from omega, from the even numbers, from the primes, from the squares. The first row has 1 in box 0. The "
       "second adds 0 in box 1, the third adds 0 in box 2. The last two rows add nothing. A ring marks the box where b "
       "and the set of the row differ: boxes 0, 1, 2, 0 and 1.")


@figure("f9-fpos-opening", size=(FULL * 0.95, 2.2), alt=ALT)
def opening(c):
    for k in range(N):
        c.label((k + 0.5, 0.35), str(k), pos="center", size="scriptsize", color="muted")
    for n, ((name, _), (p, new, ring)) in enumerate(zip(SETS, ROWS)):
        y = -1.25 * n
        c.label((-0.5, y - 0.5), "b \\ne " + name, pos="left", size="footnotesize", gap=2)
        for k in range(N):
            c.polygon([(k, y), (k + 1, y), (k + 1, y - 1), (k, y - 1)], color="muted", width=0.5,
                      fill=tint("accent", 0.8) if k == new else None)
            if k in p:
                c.label((k + 0.5, y - 0.5), str(int(p[k])), pos="center", size="footnotesize",
                        color="accent" if k == new else "ink")
        c.circle((ring + 0.5, y - 0.5), 0.41, color="accent", width=0.9)
        c.label((N + 0.4, y - 0.5), f"p_{n + 1}", pos="right", size="footnotesize", gap=2)
