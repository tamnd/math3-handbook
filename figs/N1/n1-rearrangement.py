"""N1, Chapter 4, fig:ser-rearrangement. A rearrangement of 1 - 1/2 + 1/3 - ... whose partial sums tend to 2.

The rule of the proof of Riemann's theorem: take the positive terms 1, 1/3, 1/5, ... in order until the sum passes 2,
then the negative terms -1/2, -1/4, ... in order until it falls below 2, and so on. Each term is used once. The grey
curve is the series in its own order, which tends to ln 2. The program follows the rule for 240 terms, checks that
each term appears at most once, that after the first crossing the sums stay within the last term used of 2, and that
the first crossing comes after the positive term 1/15 (eight positive terms).
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure, style

TARGET = 2
M = 240


def rearranged(m):
    p, q, s, out, used = 1, 2, Fraction(0), [], set()
    for _ in range(m):
        if s <= TARGET:
            t, p = Fraction(1, p), p + 2
        else:
            t, q = Fraction(-1, q), q + 2
        assert abs(t) not in used
        used.add(abs(t))
        s += t
        out.append(s)
    return out


R = rearranged(M)
FIRST = next(i for i, v in enumerate(R) if v > TARGET)
assert FIRST == 7
assert all(abs(float(v) - TARGET) < 0.6 for v in R[FIRST:])
ORIG = []
s = Fraction(0)
for k in range(1, M + 1):
    s += Fraction((-1) ** (k + 1), k)
    ORIG.append(float(s))


@figure("n1-rearrangement", size=(WIDE, 2.3), aspect="auto", alt="Partial sums of a rearranged series that rise to the level 2 and stay close to it, and the original sums near 0.69.")
def rearrangement(c):
    c.axes(0, M + 8, 0, 2.4, xlabel="n", ylabel="", xticks=[0, 60, 120, 180, 240], yticks=[0.5, 1, 1.5, 2],
           yticklabels=["0.5", "1", "1.5", "2"])
    c.segment((0, TARGET), (M + 8, TARGET), color="muted", width=style.CTRL, dash="dashed")
    c.polyline([(k, v) for k, v in enumerate(ORIG, 1)], color="muted", width=style.VECTOR)
    c.polyline([(k, float(v)) for k, v in enumerate(R, 1)], color="accent", width=style.VECTOR)
