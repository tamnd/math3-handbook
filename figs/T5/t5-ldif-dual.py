"""T5, Chapter 8, fig:ldif-dual. The dual of the valuation ring of Q_2(sqrt 2) for the trace.

The trace of a + b sqrt 2 is 2a. On the level n of v_L the smallest valuation of a is the ceiling of n/2.
"""

from mhb.figlib import FULL, figure


def largest(n):
    """The valuation of the largest trace of an element with v_L >= n."""
    return min(1 + a for a in range(-20, 20) if 2 * a >= n)


LEVELS = range(-5, 5)
TRACE = {n: largest(n) for n in LEVELS}
START = min(n for n in range(-15, 15) if all(largest(m) >= 0 for m in range(n, 16)))
assert START == -3 and TRACE[-4] == -1 and TRACE[-3] == 0

ALT = ("Two rows of points. The upper row has the levels -5 to 4 of v_L, and the band of the dual begins at the level "
       "-3. The lower row has the valuations -1 to 3 of traces. The levels -5 and -4 go to -1, the levels -3 and -2 go "
       "to 0, and each next pair goes one step further.")


def name(n):
    i = n // 2
    if n % 2 == 0:
        return "1" if i == 0 else ("2" if i == 1 else f"2^{{{i}}}")
    return r"\sqrt2" if i == 0 else (r"2\sqrt2" if i == 1 else rf"2^{{{i}}}\sqrt2")


@figure("t5-ldif-dual", size=(FULL, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-6.6, 7.0, -1.2, 4.2)
    c.region([(START - 0.45, 2.55), (4.6, 2.55), (4.6, 3.45), (START - 0.45, 3.45)], color="accent")
    c.label((-5.65, 3.0), "v_L", pos="left", size="footnotesize", color="muted", gap=0)
    c.label((-5.65, 0.0), "v_K", pos="left", size="footnotesize", color="muted", gap=0)
    for n in LEVELS:
        inside = n >= START
        x = 2 * TRACE[n]
        c.arrow((n, 2.88), (x + (n - x) * 0.05, 0.15), color="accent" if inside else "muted", width=0.8)
        c.point((n, 3.0), color="accent" if inside else "muted")
        c.label((n, 3.3), str(n), pos="center", size="scriptsize", color="muted", gap=0)
        c.label((n, 3.85), name(n), pos="center", size="scriptsize", gap=0)
    for v in range(-1, 4):
        c.point((2 * v, 0), color="ink")
        c.label((2 * v, -0.55), str(v), pos="center", size="footnotesize", gap=0)
