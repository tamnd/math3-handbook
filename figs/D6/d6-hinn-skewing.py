"""D6, Chapter 3, fig:hinn-skewing. One variable split off from m_21.

The program builds m_21 in the variables y, x_1, ..., x_4 as a dictionary of monomials, collects the terms by the
power of y, and checks that the coefficient of y^0 is m_21(x), of y^1 is m_2(x), of y^2 is m_1(x), and that no
higher power of y occurs. These are h_0^perp m_21, h_1^perp m_21 and h_2^perp m_21.
"""

from itertools import permutations

from mhb.figlib import FULL, figure, style, tint

NV = 5  # y and x_1, ..., x_4


def m(lam, nv):
    out = {}
    for perm in set(permutations(tuple(lam) + (0,) * (nv - len(lam)))):
        out[perm] = 1
    return out


M21 = m((2, 1), NV)
BY_Y = {}
for exp, c in M21.items():
    BY_Y.setdefault(exp[0], {})[exp[1:]] = c
assert sorted(BY_Y) == [0, 1, 2]
assert BY_Y[0] == m((2, 1), NV - 1)
assert BY_Y[1] == m((2,), NV - 1)
assert BY_Y[2] == m((1,), NV - 1)

ALT = ("A box on the left holds m_21 in the variables y, x_1, x_2, and so on. Three arrows lead to three boxes on the "
       "right. The top box collects the terms without y and holds m_21 of x. The middle box collects the terms with "
       "y to the first power and holds y times m_2 of x, so h_1 perp m_21 = m_2. The bottom box collects the terms "
       "with y squared and holds y squared times m_1 of x, so h_2 perp m_21 = m_1.")


def box(c, x, y, w, text, k=0.8):
    c.rounded_rect(x - w / 2, y - 0.22, x + w / 2, y + 0.22, 0.08, fill=tint("accent", k), color="ink",
                   width=style.CTRL)
    c.label((x, y), text, pos="center", size="small")


@figure("d6-hinn-skewing", size=(FULL * 0.8, 1.9), alt=ALT)
def skewing(c):
    box(c, 0.0, 0.0, 2.0, "m_{21}(y, x_1, x_2, \\dots)", k=0.55)
    rows = [(0.65, "y^0 \\, m_{21}(x)", "h_0^\\perp m_{21} = m_{21}"),
            (0.0, "y^1 \\, m_{2}(x)", "h_1^\\perp m_{21} = m_2"),
            (-0.65, "y^2 \\, m_{1}(x)", "h_2^\\perp m_{21} = m_1")]
    for y, a, b in rows:
        c.arrow((1.05, 0.0), (2.35, y), color="muted", width=style.CTRL)
        box(c, 3.2, y, 1.6, a)
        c.label((4.15, y), b, pos="right", size="footnotesize", color="muted")
