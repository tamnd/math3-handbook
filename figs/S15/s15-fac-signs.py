"""S15, Chapter 5, fig:fac-signs.

A table of two rows (c > 0, c < 0) and two columns (b > 0, b < 0). Each cell gives the signs of p and q in
x^2 + bx + c = (x + p)(x + q), and an example. Checked: the four examples factor as written.
"""
from mhb.figlib import WIDE, figure, style

EX = {(1, 1): (5, 6, 2, 3), (1, -1): (-5, 6, -2, -3), (-1, 1): (1, -6, 3, -2), (-1, -1): (-1, -6, -3, 2)}
for (cs, bs), (b, c, p, q) in EX.items():
    assert p + q == b and p * q == c and (c > 0) == (cs > 0) and (b > 0) == (bs > 0)
CW, RH, HW, HH = 2.1, 0.9, 0.9, 0.45


@figure("s15-fac-signs", size=(WIDE, 1.7), alt="A table with the columns b greater than 0 and b less than 0, and the rows c greater than 0 and c less than 0. For c greater than 0 both numbers have the sign of b. For c less than 0 the signs differ, and the number with the larger absolute value has the sign of b. Each cell has an example.")
def signs(c):
    top = 2 * RH
    for x in (0, CW, 2 * CW):
        c.segment((x, 0), (x, top + HH), color="muted", width=style.CONSTR)
    c.segment((-HW, 0), (2 * CW, 0), color="muted", width=style.CONSTR)
    c.segment((-HW, RH), (2 * CW, RH), color="muted", width=style.CONSTR)
    c.segment((-HW, top), (2 * CW, top), color="ink", width=style.AXIS)
    c.segment((0, 0), (0, top + HH), color="ink", width=style.AXIS)
    c.label((CW / 2, top + HH / 2), "b > 0", pos="center", size="footnotesize")
    c.label((1.5 * CW, top + HH / 2), "b < 0", pos="center", size="footnotesize")
    c.label((-HW / 2, 1.5 * RH), "c > 0", pos="center", size="footnotesize")
    c.label((-HW / 2, 0.5 * RH), "c < 0", pos="center", size="footnotesize")
    c.region([(0, RH), (2 * CW, RH), (2 * CW, top), (0, top)], color="accent", k=0.93)
    rule = {(1, 1): r"p > 0,\ q > 0", (1, -1): r"p < 0,\ q < 0", (-1, 1): r"\text{larger in absolute value} > 0",
            (-1, -1): r"\text{larger in absolute value} < 0"}
    for (cs, bs), (b, cc, p, q) in EX.items():
        x = CW / 2 if bs > 0 else 1.5 * CW
        y = 1.5 * RH if cs > 0 else 0.5 * RH
        c.label((x, y + 0.17), rule[(cs, bs)], pos="center", size="scriptsize", color="accent")
        sb = ("+ " if b > 0 else "- ") + ("" if abs(b) == 1 else str(abs(b))) + "x"
        sc = f"+ {cc}" if cc > 0 else f"- {-cc}"
        sp = f"+ {p}" if p > 0 else f"- {-p}"
        sq = f"+ {q}" if q > 0 else f"- {-q}"
        c.label((x, y - 0.17), f"x^2 {sb} {sc} = (x {sp})(x {sq})", pos="center", size="scriptsize")
