"""F3, Chapter 8, fig:cof-cofinal. A cofinal subset of ω + ω.

The points stand for 0, 1, 2, ... and ω, ω + 1, ω + 2, .... The set of the even points ω + 2n, in colour, is cofinal:
each point lies at or below one of them. The set ω of the first row is not cofinal: ω lies above all of it.
"""

from mhb.figlib import FULL, figure

N = 6
FIRST = [(0, n) for n in range(N)]
SECOND = [(1, n) for n in range(N)]
COFINAL = [p for p in SECOND if p[1] % 2 == 0]
# in the truncated model each point lies at or below some point of the cofinal set, except the top odd one
assert all(any(q >= p for q in COFINAL) for p in FIRST + SECOND[:-1])
assert not any(q >= SECOND[0] for q in FIRST)

ALT = ("A line of points: 0, 1, 2, 3, 4, 5, dots, then omega, omega plus 1, up to omega plus 5, dots. The points "
       "omega, omega plus 2 and omega plus 4 are in colour and form the cofinal set. A brace under the first block "
       "says not cofinal.")


def x(p):
    return 0.42 * p[1] + p[0] * (0.42 * N + 0.6)


@figure("f3-cof-cofinal", size=(FULL * 0.85, 1.3), alt=ALT)
def cofinal(c):
    c.polyline([(-0.1, 0), (x((1, N)) + 0.2, 0)], color="muted", width=0.5)
    for p in FIRST + SECOND:
        hot = p in COFINAL
        c.point((x(p), 0), r=2.0 if hot else 1.4, color="accent" if hot else "ink")
        name = str(p[1]) if p[0] == 0 else (r"\omega" if p[1] == 0 else rf"\omega{{+}}{p[1]}")
        c.label((x(p), 0), name, pos="above", size="scriptsize", color="accent" if hot else "ink")
    c.label((x((0, N)) - 0.05, 0), r"\dots", pos="above", size="scriptsize")
    c.label((x((1, N)), 0), r"\dots", pos="above", size="scriptsize")
    c.brace((x((0, N - 1)), -0.12), (x((0, 0)), -0.12), r"\omega\text{: not cofinal}", size="scriptsize")
    c.brace((x((1, N - 1)), -0.12), (x((1, 0)), -0.12), r"\{\omega + 2n\}\text{: cofinal}", size="scriptsize")
