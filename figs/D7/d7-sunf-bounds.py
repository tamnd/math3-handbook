"""D7, Chapter 7, fig:sunf-bounds. The logarithms of a_r(w) = (r - 1)(w!)^(1/w) and b_r(w) = 32 r (floor(log2 w) + 1).
Checked with integers, a_r(w) > b_r(w) iff (r - 1)^w w! > b_r(w)^w: for r = 3 the sign changes once up to 4096, between
1430 and 1431; for r = 10 the inequality holds for 963 to 1023, fails for 1024 to 1058, and holds from 1059 to 4096."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402


def b(r, w):
    return 32 * r * w.bit_length()


def loga(r, w):
    return math.log2(r - 1) + math.lgamma(w + 1) / math.log(2) / w


TOP = 4096
FACT = [1]
for i in range(1, TOP + 1):
    FACT.append(FACT[-1] * i)


def runs(r):
    """The ranges of w up to TOP in which a_r(w) > b_r(w)."""
    out = []
    for w in range(1, TOP + 1):
        if (r - 1) ** w * FACT[w] > b(r, w) ** w:
            if out and out[-1][1] == w - 1:
                out[-1][1] = w
            else:
                out.append([w, w])
    return out


assert runs(3) == [[1431, TOP]]
assert runs(10) == [[963, 1023], [1059, TOP]]

ALT = ("Two panels. On the left, for r equal to 3 and w from 1 to 3000, a curve rises and crosses a step line one time, "
       "between 1430 and 1431. On the right, for r equal to 10 and w from 940 to 1080, a rising curve crosses a step at "
       "963, the step jumps above it at 1024, and the curve crosses again at 1059.")


def steps(c, r, x0, x1):
    cuts = [x0] + [2**k for k in range(13) if x0 < 2**k < x1] + [x1]
    for u, v in zip(cuts, cuts[1:]):
        y = math.log2(b(r, u))
        c.segment((u, y), (v, y), color="ink", width=1.0)
        if v != x1:
            c.segment((v, y), (v, math.log2(b(r, v))), color="muted", width=style.CTRL, dash="dashed")


@figure("d7-sunf-bounds", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt=ALT)
def draw(p, q):
    ws = list(range(1, 40)) + list(range(40, 3001, 20))
    p.axes(0, 3000, 0, 12, xlabel="w", ylabel="", xticks=[1000, 1431, 2000, 3000], yticks=[0, 4, 8, 12], over=0)
    p.curve([(w, loga(3, w)) for w in ws])
    steps(p, 3, 1, 3000)
    p.segment((1431, 0), (1431, loga(3, 1431)), color="muted", width=style.CTRL, dash="dashed")
    p.point((1431, loga(3, 1431)), color="accent")
    p.label((500, loga(3, 500)), r"\log_2 a_3", pos="below right", color="accent", size="footnotesize")
    p.label((300, math.log2(b(3, 300))), r"\log_2 b_3", pos="above", size="footnotesize")
    y0 = 11.60
    q.axes(940, 1080, y0, 11.82, xlabel="w", ylabel="", xticks=[963, 1024, 1059], yticks=[11.65, 11.7, 11.75, 11.8],
           origin=(940, y0), over=0)
    q.curve([(w, loga(10, w)) for w in range(940, 1081)])
    steps(q, 10, 940, 1080)
    for w in (963, 1059):
        q.segment((w, y0), (w, loga(10, w)), color="muted", width=style.CTRL, dash="dashed")
        q.point((w, loga(10, w)), color="accent")
    q.label((985, loga(10, 985)), r"\log_2 a_{10}", pos="above left", color="accent", size="footnotesize")
    q.label((1040, math.log2(b(10, 1040))), r"\log_2 b_{10}", pos="above", size="footnotesize")
