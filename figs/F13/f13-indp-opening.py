"""F13, Chapter 6, fig:indp-opening. The first nine terms of the Goodstein sequence from 4, computed from the rule. The other
programs f13-indp-*.py take the codes and the sequence from here.
"""

import importlib.util
import pathlib

from mhb.figlib import FULL, figure, tint

_s = importlib.util.spec_from_file_location("f13onot", pathlib.Path(__file__).with_name("f13-onot-codes.py"))
T = importlib.util.module_from_spec(_s)
_s.loader.exec_module(T)


def code(b, m):
    """o_b(m): the code of m in hereditary base b, with omega for b."""
    out, e = (), 0
    while m:
        m, r = divmod(m, b)
        out = (code(b, e),) * r + out
        e += 1
    return out


def value(c, a):
    """v_c(a): the number with c for omega."""
    return sum(c ** value(c, e) for e in a)


def terms(b, m, count):
    out = []
    while len(out) < count:
        a = code(b, m)
        assert value(b, a) == m and T.is_code(a)
        out.append((b, m, a))
        if m == 0:
            break
        b, m = b + 1, value(b + 1, a) - 1
    return out


TERMS = terms(2, 4, 9)
assert [m for _, m, _ in TERMS] == [4, 26, 41, 60, 83, 109, 139, 173, 211]
assert all(p[2] > q[2] for p, q in zip(TERMS, TERMS[1:]))

HI = 2.15
ALT = ("Two pictures side by side. On the left stand nine columns that become higher from left to right. Under them are the bases "
       "2 to 10, and over them the numbers 4, 26, 41, 60, 83, 109, 139, 173, 211. On the right is a staircase with nine steps "
       "that goes down from left to right. On the highest step stands omega to the power omega. On the next steps stand the "
       "ordinals of the terms in the bases 3 to 10, from omega squared times 2 + omega times 2 + 2 down to omega squared "
       "times 2 + omega + 1.")


@figure("f13-indp-opening", size=(FULL, HI), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, W, 0, H)
    y0, dx, h = 0.85, 0.62, 3.75
    for i, (b, m, _) in enumerate(TERMS):
        x, y = 0.35 + dx * i, y0 + h * m / 220
        c.polygon([(x, y0), (x + 0.4, y0), (x + 0.4, y), (x, y)], fill=tint("accent", 0.65), color="accent", width=0.6)
        c.label((x + 0.2, y + 0.2), str(m), pos="center", size="footnotesize")
        c.label((x + 0.2, y0 - 0.25), str(b), pos="center", size="footnotesize", color="muted")
    c.segment((0.2, y0), (0.35 + dx * 9, y0), width=0.6)
    c.text((0.3 + dx * 4.5, 0.2), "base", size="footnotesize", color="muted")
    x0, tread, drop = 6.6, 0.44, 0.44
    pts = []
    for i, (_, _, a) in enumerate(TERMS):
        x, y = x0 + tread * i, H - 0.45 - drop * i
        pts += [(x, y), (x + tread, y)]
        c.label((x + tread + 0.08, y + 0.02), T.tex(a), pos="right", size="footnotesize", gap=0)
    c.polyline(pts + [(pts[-1][0], pts[-1][1] - drop)], width=0.9)
    c.text((x0 + 1.0, 0.2), "ordinals", size="footnotesize", color="muted")
