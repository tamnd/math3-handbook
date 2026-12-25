"""A9, Chapter 11, fig:hwm-verma-sl2. The Verma module M(3) of sl_2 with its submodule M(-5).

The program checks the brackets of the formulas for M(3) on the drawn vectors, finds the index i >= 1 with e v_i = 0, and
checks that the weight there is -m - 2.
"""

from mhb.figlib import FULL, figure, tint

M, TOP = 3, 6
E = [M - i + 1 if i > 0 else 0 for i in range(TOP + 2)]   # e v_i = E[i] v_(i-1)
F = [i + 1 for i in range(TOP + 2)]                       # f v_i = F[i] v_(i+1)
H = [M - 2 * i for i in range(TOP + 2)]
assert all(F[i] * E[i + 1] - (E[i] * F[i - 1] if i else 0) == H[i] for i in range(TOP + 1))
CUT = [i for i in range(1, TOP + 2) if E[i] == 0]
assert CUT == [M + 1] and H[M + 1] == -M - 2 == -5

STEP = 1.35
ALT = ("The basis vectors v_0 to v_6 of M(3) in a row, followed by dots, with the weights 3, 1, -1, -3, -5, -7, -9 below. "
       "Arrows of f lead to the right with the coefficients 1 to 6. Arrows of e lead to the left with the coefficients "
       "3, 2, 1 up to v_3 and -1, -2 from v_5 on. There is no arrow of e from v_4 to v_3. The part from v_4 on is "
       "shaded and labeled M(-5), and the first four vectors are labeled V(3).")


def arc(x0, x1, y, bend):
    return [(x0 + (x1 - x0) * t / 12, y + bend * 4 * (t / 12) * (1 - t / 12)) for t in range(13)]


@figure("a9-hwm-verma-sl2", size=(FULL, 2.1), alt=ALT)
def verma(c):
    left = CUT[0] * STEP - 0.42
    c.rounded_rect(left, -1.32, TOP * STEP + 1.25, 1.02, 0.12, fill=tint("accent", 0.85), color="muted", width=0.5)
    for i in range(TOP + 1):
        x = i * STEP
        c.circle((x, 0), 0.28, fill="white", color="muted", width=0.6)
        c.label((x, 0), f"v_{i}", pos="center", size="footnotesize")
        c.label((x, -1.08), str(H[i]), pos="center", size="footnotesize", color="muted")
        if i < TOP:
            c.path(arc(x + 0.27, x + STEP - 0.27, 0.2, 0.25), color="accent", width=0.8, arrow="->", smooth=True)
            c.label((x + STEP / 2, 0.72), str(F[i]), pos="center", size="footnotesize", color="accent")
            if E[i + 1] != 0:
                c.path(arc(x + STEP - 0.27, x + 0.27, -0.2, -0.25), color="ink", width=0.8, arrow="->", smooth=True)
                c.label((x + STEP / 2, -0.72), str(E[i + 1]), pos="center", size="footnotesize")
    c.label((TOP * STEP + 0.75, 0), r"\cdots", pos="center")
    c.label((-0.75, 0.5), "f", pos="center", color="accent")
    c.label((-0.75, -0.5), "e", pos="center")
    c.label((-0.75, -1.08), "h", pos="center", color="muted")
    c.text((1.5 * STEP, 1.32), rf"quotient $V({M})$", size="footnotesize")
    c.text(((left + TOP * STEP + 1.25) / 2, 1.32), rf"submodule $M({H[M + 1]})$", size="footnotesize", color="accent")
